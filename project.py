"""Offline builder and editorial checks. Python 3.10+, standard library."""
import argparse
import collections
import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
ROUND = ROOT / 'rounds/001'
REVIEWERS = ('opus', 'helium')
CHOICES = ('open', 'keep', 'split', 'merge', 'reject')
EVIDENCE = ('unverified', 'database', 'attested', 'elicited', 'reconstructed', 'constructed')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, f'Duplicate JSON field {k}')
        result[k] = v
    return result


def load(path):
    return json.loads(path.read_text(encoding='utf8'), object_pairs_hook=unique)


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf8')


def csv_rows(archive, filename):
    with archive.open(filename) as stream:
        yield from csv.DictReader(io.TextIOWrapper(stream, encoding='utf-8-sig', newline=''))


def verify(archive):
    expected = load(ROOT / 'data/manifest.json')
    require(sorted(archive.namelist()) == sorted(expected['sha256']), 'Unexpected snapshot contents')
    for file, digest in expected['sha256'].items():
        with archive.open(file) as stream:
            h = hashlib.sha256()
            for block in iter(lambda: stream.read(1048576), b''):
                h.update(block)
        require(h.hexdigest() == digest, f'Changed source file {file}')
    return expected


def index(archive, manifest):
    languages, features = {}, {}
    for db in ('grambank', 'wals'):
        def read(table):
            return csv_rows(archive, db + '-' + table + '.csv')
        labels = {r['ID']: [r['Name'], r['Glottocode'], r['Macroarea']] for r in read('languages')}
        for r in read('parameters'):
            features[r['ID']] = dict(n=r['Name'], d=db, c={}, x={})
        for r in read('codes'):
            f = features[r['Parameter_ID']]
            f['c'][r['ID'].split('-', 1)[1]] = r['Description'] if db == 'grambank' else r['Name']
        groups = collections.defaultdict(dict)
        members = set()
        for r in read('values'):
            k, i = r['Parameter_ID'], r['Language_ID']
            c = r['Code_ID'].split('-', 1)[-1] or '?'
            require(c in features[k]['c'] or c == '?', f'Bad code {k} {c}')
            require(i not in groups[k], f'Duplicate measurement {k} {i}')
            groups[k][i] = c
            members.add(i)
            if k in ('GB036', 'GB037', 'GB058', 'GB151') and i in BASE:
                features[k]['x'][i] = r['Source']
        require(sum(map(len, groups.values())) == manifest['source_rows'][db], 'Source count changed')
        ids = sorted(members, key=lambda i: (labels[i][0].lower(), i))
        languages[db] = {i: labels[i] for i in ids}
        # One character per source variety. The first two slots distinguish missing and unknown.
        for k, values in groups.items():
            f = features[k]
            f['keys'] = ['-', '?'] + list(f['c'])
            f['v'] = ''.join(chr(65 + f['keys'].index(values.get(i, '-'))) for i in ids)
    require(len(features) == 387 and all('v' in f for f in features.values()), 'Unexpected feature set')
    require(len(BASE) == len(set(BASE)) == 13 and set(BASE) <= languages['grambank'].keys(), 'Invalid baseline')
    return languages, features


def sounds(archive, manifest):
    inventories, segments = {}, {}
    with zipfile.ZipFile(io.BytesIO(archive.read('phones.zip'))) as phones:
        for count, row in enumerate(csv_rows(phones, phones.namelist()[0]), 1):
            i, g = row['InventoryID'], row['GlyphID']
            inventories[i] = [row[k] for k in ('LanguageName', 'SpecificDialect', 'Source', 'Glottocode')]
            if g not in segments:
                attributes = {k: v for k, v in list(row.items())[13:] if v not in ('0', 'NA', '')}
                segments[g] = [row['Phoneme'], row['SegmentClass'], [], attributes]
            segments[g][2].append(i)
    require(count == manifest['phoneme_rows'] and len(segments) == 3141 and len(inventories) == 3020,
            'Sound counts changed')
    return inventories, segments


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def catalog(features):
    reading = load(ROOT / 'catalog/reading.json')
    require(all(filled(v['name']) and v['url'].startswith('https://') for v in reading.values()), 'Bad reading')
    ops = {}
    for path in sorted((ROOT / 'catalog/tests').glob('*.json')):
        r = load(path)
        i = r['i']
        require(type(i) is int and i > 0 and path.stem == f'{i:03}' and i not in ops, f'ID collision {path}')
        require(r['s'] in list('DPRGU') and all(filled(r[k]) for k in ('n','a','b')), f'Bad record {i}')
        for k in ('l','r','features'):
            require(isinstance(r.get(k, []), list) and all(map(filled, r.get(k, []))), f'Bad {k} on {i}')
        require(set(r['r']) <= reading.keys() and set(r.get('features', [])) <= features.keys(), f'Bad link {i}')
        require(r['r'] or r.get('features'), f'Missing evidence lead {i}')
        if i >= 60:
            require(filled(r.get('m')) and filled(r.get('z')), f'Provide hypothesis and rival for {i}')
        ops[i] = r
    require(set(range(1, 70)) <= set(ops), 'Keep founding IDs, including superseded ones')
    return ops, reading


def review(record, reviewer, ids, filename):
    require(reviewer in REVIEWERS and record['reviewer'] == reviewer, 'Wrong reviewer folder')
    i = record['test_id']
    require(type(i) is int and i in ids, 'Unknown test')
    require(record['round'] == '001' and i in (60,61), 'Outside round 001')
    require(filename == f'001-{i:03}.json', 'Review filename must match round and test')
    for field in ('claim','variety','source','locator','alternative','reversal_condition'):
        require(filled(record.get(field)), f'Incomplete review field {field}')
    require(record['decision'] in CHOICES and record['evidence'] in EVIDENCE, 'Unknown decision or evidence')
    if record['evidence'] in ('constructed','unverified'):
        require(record['decision'] == 'open', 'Speculation alone cannot settle a claim')


def reconcile(ops):
    reports = {}
    for p in sorted((ROOT / 'reviews').rglob('*.json')):
        require(p.parent.parent == ROOT / 'reviews', f'Unexpected path {p}')
        r = load(p)
        review(r, p.parent.name, ops, p.name)
        reports.setdefault(r['test_id'], {})[r['reviewer']] = r
    for i in (60, 61):
        answers = reports.get(i, {})
        state = 'pending' if len(answers) < 2 else ('disagree' if len({r['decision'] for r in answers.values()})>1 else 'same recommendation')
        print(f'{i:03} {state}', {k:v['decision'] for k,v in answers.items()})
    for p in (ROOT / 'decisions').glob('*.json'):
        d = load(p)
        i = d['test_id']
        require(i in reports and len(reports[i]) == 2 and p.name == f'001-{i:03}.json', 'Need two reviews')
        require(d['decision'] in CHOICES and filled(d.get('rationale')) and filled(d.get('editor')), 'Incomplete decision')


BASE = load(ROOT / 'catalog/comparisons.json')


def run(action):
    with zipfile.ZipFile(ROOT / 'data/snapshot.zip') as archive:
        manifest = verify(archive)
        languages, features = index(archive, manifest)
        ops, reading = catalog(features)
        reconcile(ops)
        if action == 'check':
            return
        inventories, segments = sounds(archive, manifest)
    OUT.mkdir(exist_ok=True)
    ordered = [ops[i] for i in sorted(ops)]
    save(OUT / 'operations.json', ordered)
    payload = dict(ops=ordered, refs={k:v['url'] for k,v in reading.items()},
                   names={k:v['name'] for k,v in reading.items()}, base=BASE,
                   L=languages, F=features, U=inventories, S=segments)
    page = (ROOT / 'web/template.html').read_text(encoding='utf8')
    require(page.count('@@DATA@@') == 1, 'Missing data placeholder')
    blob = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    (OUT / 'Grammar-Atlas.html').write_bytes(page.replace('@@DATA@@', blob).encode('utf8'))
    print(f'Built {len(ordered)} tests, {len(features)} features and {len(segments)} sound labels.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['check','build'])
    try:
        run(parser.parse_args().action)
    except (KeyError, ValueError, TypeError, OSError, zipfile.BadZipFile) as err:
        sys.exit(f'Project check failed: {err}')
