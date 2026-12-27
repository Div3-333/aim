import io
import json
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import project as app
from tools import packets


def sample(who):
    r = app.load(app.ROUND / 'review-template.json')
    r.update(reviewer=who, claim='test', variety='test', source='test', locator='test',
             alternative='test', reversal_condition='test', evidence='database', decision='keep')
    return r


class Checks(unittest.TestCase):
    def test_original_ids(self):
        fs = {p.stem for p in (app.ROOT / 'catalog/tests').glob('*.json')}
        self.assertTrue({f'{i:03}' for i in range(1,70)} <= fs)

    def test_duplicate_fields(self):
        with self.assertRaises(ValueError):
            app.unique([('i',1),('i',2)])

    def test_reviewer_isolation(self):
        with self.assertRaises(ValueError):
            app.review(sample('opus'),'helium',{60},'001-060.json')

    def test_mixed_ids(self):
        with self.assertRaises(ValueError):
            app.review(sample('opus'),'opus',{60,61},'001-061.json')

    def test_speculation(self):
        with self.assertRaises(ValueError):
            app.review(dict(sample('opus'),evidence='constructed'),'opus',{60},'001-060.json')

    def test_disagreement(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(app,'ROOT',Path(temp)):
            for who in app.REVIEWERS:
                p = Path(temp)/'reviews'/who
                p.mkdir(parents=True)
                r = sample(who)
                if who=='helium':
                    r['decision']='split'
                app.save(p/'001-060.json',r)
            out=io.StringIO()
            with redirect_stdout(out):
                app.reconcile({60,61})
            self.assertIn('060 disagree',out.getvalue())
            self.assertIn('061 pending',out.getvalue())
            self.assertFalse((Path(temp)/'decisions').exists())

    def test_packets(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(packets,'OUT',Path(temp)):
            packets.packets()
            samples=[]
            for who in app.REVIEWERS:
                with zipfile.ZipFile(Path(temp)/f'Round-001-{who.title()}.zip') as z:
                    self.assertEqual(json.loads(z.read('review-template.json'))['reviewer'],who)
                    self.assertFalse(any('reviews/' in f or 'decisions/' in f for f in z.namelist()))
                    samples.append(z.read('evidence.json'))
            self.assertEqual(*samples)
            self.assertEqual(len(json.loads(samples[0])['measurements']),30)
