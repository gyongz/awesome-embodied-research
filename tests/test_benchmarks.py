import json
from pathlib import Path
import tempfile
from unittest import TestCase
from unittest.mock import patch

import benchmarks as b
import radar


class BoardTests(TestCase):
    def test_valid_zero_invalid_and_duplicate(self):
        self.assertEqual(b.number(0), 0)
        for bad in (-1, 101, True, '1', None, float('nan')):
            with self.assertRaises(ValueError):
                b.number(bad)
        with self.assertRaises(ValueError):
            b.entry('test', 'lab', [0], url='javascript:void(0)')
        row = b.entry('test', 'lab', [34])
        for entries in [[], [row, row]]:
            with self.assertRaises(ValueError):
                b.board('a', 'A', 'source', '2026-12-16', 'test', ['score'], entries)

    def test_tied_scores_and_independent_columns(self):
        rows = [b.entry(k, 'lab', scores) for k, scores in [('A',[90,22]),('B',[68,75]),('C',[90,40])]]
        self.assertEqual([(i,r['name']) for i,r in b.ranked(rows)], [(1,'A'),(1,'C'),(3,'B')])
        self.assertEqual([r['name'] for _,r in b.ranked(rows,1)], ['B','C','A'])

    def test_twin_training_protocols_and_eligibility(self):
        info = dict(id='robotwin2', train_data='50 tasks', eval_protocol='100 trials/task', updated='2026-12-01')
        first = dict(name='Example', contributor='A', setting='cotrain', easy_mean=70, hard_mean=31.01)
        records = [first, dict(first, setting='sft'), dict(first, name='ignored', ranking_eligible=False)]
        one, two = b.twin(json.dumps(dict(board=info, entries=records)))
        self.assertEqual([one['id'], two['id']], ['twin','single'])
        self.assertEqual(len(one['rows']), 1)
        self.assertEqual(one['rows'][0]['values'][0], 50.51)
        info['train_data'] = 'new protocol'
        with self.assertRaises(ValueError):
            b.twin(json.dumps(dict(board=info, entries=records)))

    def test_dojo_no_partial_agent_results_in_full_protocol(self):
        def item(name, dimensions):
            return dict(model=name, team='Lab', score=35, successRate=22,
                        dimensions={key:dict(score=21) for key in dimensions})
        data = dict(updatedAt={'iso':'2026-12-01T00:00:00Z'},
                    sim=[item('full',['open','generalization','precision','longHorizon','memory']),
                         item('partial',['generalization'])],
                    realworld=[item('real',['arxX5','piper','piperX'])])
        sim, real = b.dojo(json.dumps(data))
        self.assertEqual([r['name'] for r in sim['rows']], ['full'])
        self.assertEqual(real['rows'][0]['values'][:2], [35,22])

    def test_casa_missing_rows_rejected(self):
        html = b'''<strong>50</strong><span>Tasks</span><strong>1</strong><span>Models Evaluated</span>
        <div class="rc-lb-updated">Updated 12/15/2026</div>
        <tr data-overall="12.3" data-atomic="1" data-comp-seen="2" data-comp-unseen="3">
        <td><a class="rc-lb-policy-name" href="https://example.com/">X</a></td>
        <td class="rc-lb-submitter-cell">A &amp; B</td></tr>'''
        result = b.casa(html)[0]
        self.assertEqual(result['rows'][0]['team'], 'A & B')
        self.assertEqual(result['updated'], '2026-12-15')
        with self.assertRaises(ValueError):
            b.casa(html.replace(b'>1</strong>', b'>5</strong>'))

    @patch.dict(b.FEEDS, {'demo':'https://example.com'}, clear=True)
    def test_snapshot_survives_outage_shrink_and_rollback(self):
        def sample(count, updated):
            return [dict(id='demo', rows=[{}]*count, updated=updated)]
        previous = dict(demo=dict(boards=sample(10,'2026-12-03'), state='ok', success='2026-12-03'))
        for response in [sample(4,'2026-12-05'), sample(10,'2026-11-30')]:
            with patch.dict(b.PARSERS, {'demo':lambda _:response}):
                failed = b.refresh(previous, lambda _: b'{}', '2026-12-05')
                self.assertTrue(b.flatten(failed)[0]['stale'])
                self.assertEqual(failed['demo']['success'],'2026-12-03')
                self.assertEqual(failed['demo']['boards'],previous['demo']['boards'])
        def fail(_):
            raise TimeoutError()
        with patch.dict(b.PARSERS,{'demo': lambda _: sample(11,'2026-12-05')}):
            self.assertEqual(b.refresh(previous, fail, '2026-12-05')['demo']['state'],'error')
            recovered = b.refresh(failed, lambda _: b'{}', '2026-12-06')
        self.assertFalse(b.flatten(recovered)[0]['stale'])
        self.assertEqual(recovered['demo']['success'],'2026-12-06')


class DirectoryTests(TestCase):
    def test_names_require_boundaries(self):
        resources = {'benchmarks':[dict(name='SimplerEnv',aliases=['SIMPLER']),dict(name='LIBERO')]}
        rules = b.patterns(resources)
        self.assertFalse(b.mentions(rules, 'a simpler model', 'notlibero'))
        self.assertEqual(b.mentions(rules,'Evaluated on SIMPLER and LIBERO-Plus','')['mentions'],
                         ['SimplerEnv','LIBERO'])

    def test_sources_and_generated_readme(self):
        catalog = radar.read_json(radar.CATALOG)
        cfg = radar.read_json(radar.ROOT/'sources.json')
        cfg['curated'] = radar.read_json(radar.ROOT/'data/curated.json')
        papers,_ = radar.apply_curation(cfg,catalog)
        resources, boards = radar.research_index(radar.ROOT,papers)
        self.assertEqual(len({b['id'] for b in boards}),len(boards))
        for group in resources.values():
            for resource in group:
                self.assertTrue(radar.safe_url(resource['url']))
                self.assertTrue(set(resource.get('boards', [])) <= {b['id'] for b in boards})
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'data').mkdir()
            for name in ('resources.json','boards.json'):
                (root/'data'/name).write_bytes((radar.ROOT/'data'/name).read_bytes())
            with patch.object(radar, 'ROOT', root):
                radar.render(cfg,catalog)
                first = (root/'README.md').read_text()
                radar.render(cfg,catalog)
                self.assertEqual(first, (root/'README.md').read_text())
            for name in ['banner','search','ranking','mobile','directory']:
                path = 'assets/'+name+'.png'
                self.assertIn(path,first)
                self.assertTrue((radar.ROOT/path).read_bytes().startswith(b'\x89PNG'))
