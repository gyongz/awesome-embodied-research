import copy
import json
from pathlib import Path
import tempfile
from unittest import TestCase
from unittest.mock import Mock, patch

import build_site
import radar
import readings
from test_recovery import CONFIG, TODAY, paper


class ReadingTests(TestCase):
    def test_extract_contribution_and_mechanism_without_links(self):
        proposal = 'We introduce ArmFlow for precise control of two robot arms.'
        method = 'Our method combines visual feedback with tactile data.'
        source = 'Robot learning is a challenging research problem. ' + proposal + method + ' More at https://example.org.'
        self.assertEqual(readings.extract(source)['original'], [proposal, method])
        self.assertEqual(readings.extract(''), {})

    def test_local_dictionary(self):
        self.assertEqual(readings.clean('机器人武器的政策.'), '机械臂的策略。')

    def test_repeated_and_revised_papers(self):
        orig = paper()
        orig['first_seen'] = '2026-12-12'
        orig['reading'] = dict(version=1, original=['sentence'], zh=['译文'], edited=True)
        fresh = dict(paper(), reading=dict(version=1, original=['re-extracted']))
        merged = radar.merge_paper(orig, fresh)
        self.assertEqual(merged['reading'], orig['reading'])
        fresh.update(version=2, reading=dict(version=2, original=['updated']))
        revised = radar.merge_paper(merged, fresh)
        self.assertEqual(revised['first_seen'], orig['first_seen'])
        self.assertNotIn('zh', revised['reading'])
        self.assertEqual(radar.merge_paper(revised, orig)['reading'], revised['reading'])

    def test_type_only_with_title_evidence(self):
        self.assertEqual(radar.paper_kind('HWM-0 Technical Report'), '技术报告')
        self.assertEqual(radar.paper_kind('RoboRSIBench: a benchmark for robots'), '基准评测')
        self.assertEqual(radar.paper_kind('Robot manipulation'), '')

    def test_driving_is_not_robotics_vla(self):
        self.assertEqual(radar.topic_tags(CONFIG, 'GeoAuto for Driving VLAs', 'Vision language action models'),
                         ['自动驾驶（相邻方向）'])
        self.assertNotEqual(radar.topic_tags(CONFIG, 'Driving Frozen Vision-Based Robot Policies by Active Touch',
                                             'A robot manipulation system.'), ['自动驾驶（相邻方向）'])

    def test_old_project_link_upgraded_to_weight_link(self):
        url = 'https://huggingface.co/org/model'
        old = dict(paper(), links={'关联链接': url})
        new = dict(paper(), links={'模型线索': url})
        self.assertEqual(radar.merge_paper(old, new)['links'], new['links'])

    def test_links_distinguish_weights_and_data(self):
        links = radar.paper_links('https://huggingface.co/org/model https://huggingface.co/datasets/org/data', '')
        self.assertEqual(set(links), {'模型线索', '数据线索'})


class PublishingTests(TestCase):
    def test_daily_counts_first_seen_including_backfill(self):
        first = dict(paper(), first_seen=str(TODAY), teams={'NVIDIA':'https://example.org'},
                     reading={'zh':['摘要','方法']})
        previous = dict(paper('2612.00001'), date=str(TODAY), first_seen='2026-12-15')
        counts, report = radar.daily_report([first, previous], [], str(TODAY))
        self.assertIn('新增 1 篇论文', counts)
        self.assertNotIn('2612.00001', report)
        self.assertIn('方法与创新线索', report)
        self.assertIn('本日没有新收录的论文', radar.daily_report([], [], str(TODAY))[1])

    @patch('radar.arxiv_papers')
    @patch('radar.openalex_papers')
    @patch('radar.official_news')
    def test_new_and_existing_records_across_reruns(self, feed, openalex, arxiv):
        row = paper()
        item = dict(team='Lab', date='2026-11-05', url='https://example.org', title='Robot', kind='官方动态')
        feed.side_effect = lambda *args: args[-1].append(copy.deepcopy(item))
        arxiv.side_effect = lambda *args: args[-1].append(copy.deepcopy(row))
        config = {**CONFIG, 'news': [{'adapter':'feed','team':'Lab'}]}
        old = dict(papers=[],news=[])
        for day in [TODAY, TODAY.replace(day=17)]:
            old = radar.collect(config, old, day, day, None)
            self.assertEqual(len(old['papers']), 1)
            self.assertEqual(old['papers'][0]['first_seen'], str(TODAY))
            self.assertEqual(old['news'][0]['first_seen'], str(TODAY))

    def test_static_index_matches_curated_catalog(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            build_site.build(radar.ROOT, target)
            data = json.loads((target / 'index.json').read_text(encoding='utf8'))
            config = radar.read_json(radar.ROOT / 'sources.json')
            config['curated'] = radar.read_json(radar.ROOT / 'data/curated.json')
            rows, news = radar.apply_curation(config, radar.read_json(radar.CATALOG))
            self.assertEqual(data['papers'], rows)
            self.assertEqual(data['news'], news)
            self.assertEqual(len(rows), len(set(p['id'] for p in rows)))
            self.assertTrue(all(p['first_seen'] <= data['as_of'] for p in rows + news))
            self.assertEqual({p.name for p in target.iterdir()}, {'index.html','index.json','style.css','app.js','explore.js'})


class GitHubQuotaTests(TestCase):
    @patch.dict('os.environ', {'RADAR_GITHUB_TOKEN': 'dummy-test-value'})
    @patch('radar.urlopen')
    @patch('radar.build_opener')
    def test_no_github_token_on_other_sources(self, opener, public):
        from io import BytesIO
        client = radar.Client()
        opener.return_value.open.return_value = BytesIO(b'[]')
        client.get('https://api.github.com/orgs/NVlabs/repos')
        req = opener.return_value.open.call_args.args[0]
        self.assertEqual(req.get_header('Authorization'), 'Bearer dummy-test-value')
        self.assertNotIn('Authorization', req.headers)
        public.return_value = BytesIO(b'[]')
        client.get('https://api.github.com.example.com/orgs/NVlabs/repos')
        self.assertIsNone(public.call_args.args[0].get_header('Authorization'))
