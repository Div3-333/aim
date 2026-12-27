"""Extract review material only. Never include prior submissions or decisions."""
import json
import re
import sys
import zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from project import ROOT, ROUND, OUT, BASE, REVIEWERS, csv_rows, load, verify


def packets():
    OUT.mkdir(exist_ok=True)
    targets = ['aleu1260', 'abui1241']
    with zipfile.ZipFile(ROOT / 'data/snapshot.zip') as source:
        verify(source)
        names = {r['ID']: r['Name'] for r in csv_rows(source,'grambank-languages.csv')
                 if r['ID'] in targets + BASE}
        features = {r['ID']: r['Description'] for r in csv_rows(source,'grambank-parameters.csv')
                    if r['ID'] in ('GB036','GB037')}
        rows = [{k:r[k] for k in ('ID','Language_ID','Parameter_ID','Value','Source','Comment')}
                for r in csv_rows(source,'grambank-values.csv')
                if r['Language_ID'] in names and r['Parameter_ID'] in features]
        bib = source.read('grambank-sources.bib').decode('utf8')
    if len(rows) != 30:
        raise ValueError('Unexpected comparison rows')
    keys = {s.split('[')[0].strip() for r in rows if r['Language_ID'] in targets
            for s in r['Source'].split(';') if s.strip()}
    refs = {s.split('{',1)[1].split(',',1)[0]:s for s in re.split(r'(?m)(?=^@)',bib) if s.startswith('@') and '{' in s}
    evidence = dict(coding={'0':'coded absent','1':'coded present','?':'unknown'},labels=names,
                    definitions=features,measurements=rows,
                    tests=[load(ROOT / f'catalog/tests/{i:03}.json') for i in (60,61)])
    for reviewer in REVIEWERS:
        dest = OUT / f'Round-001-{reviewer.title()}.zip'
        with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
            z.writestr('START.md',f'Your reviewer ID is **{reviewer}**. Use it in both files.\n\n'+(ROUND/'START.md').read_text(encoding='utf8'))
            z.write(ROUND/'brief.md','brief.md')
            template = load(ROUND/'review-template.json')
            template['reviewer'] = reviewer
            z.writestr('review-template.json',json.dumps(template,indent=2))
            z.writestr('references.bib','\n'.join(refs[k] for k in sorted(keys)))
            z.writestr('evidence.json',json.dumps(evidence,ensure_ascii=False,indent=2))
            for p in ('docs/PROJECT.md','data/CREDITS.md','data/credits/grambank-README.md','data/credits/grambank-LICENSE'):
                z.write(ROOT/p,Path(p).name)
        print(dest.name,len(rows),'rows',len(keys),'references')


if __name__ == '__main__':
    packets()
