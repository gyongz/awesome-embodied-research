import contextlib
from datetime import date, datetime
from io import BytesIO, StringIO
import json
import tempfile
from pathlib import Path
from unittest import TestCase
from unittest.mock import Mock, patch
from urllib.error import HTTPError

import evidence
import radar

CONFIG = radar.read_json(radar.ROOT / 'sources.json')
CONFIG['curated'] = {'papers': {}, 'news': [], 'exclude_papers': []}
TODAY = date(2026, 12, 16)


def paper(ident='2612.01730'):
    return {
        'id': 'arxiv:' + ident, 'version': 1, 'title': 'Robot learning',
        'teams': {}, 'links': {}, 'tracks': ['机器人学习 / 数据与评测'],
        'date': '2026-12-01', 'url': 'https://arxiv.org/abs/' + ident,
    }


class EvidenceTests(TestCase):
    def test_only_author_section_counts(self):
        page = '''
            <div class="ltx_authors"><span>Wei<sup>1</sup></span>
            <div>Horizon Robotics HoloBrain Team</div> jane@nvidia.com
            <a href="https://foo.net">Tencent</a></div>
            <p>Unitree and Xiaomi</p>'''
        self.assertEqual(evidence.author_teams(CONFIG, page, 'url'), {'Horizon Robotics': 'url'})

    def test_funding_and_internship_notes_are_not_affiliations(self):
        page = ('<div class="ltx_authors">University. Supported by NVIDIA and Tencent. '
                'Work done during an internship at ByteDance.</div>')
        self.assertEqual(evidence.author_teams(CONFIG, page, 'url'), {})

    def test_both_project_identity_and_paper_backlink_required(self):
        row = paper()
        url = 'https://robotics.xiaomi.com/robot-project'
        row['links'] = {'项目': url}
        for data in [b'robotics', b'arXiv:2612.01731', b'arXiv:2612.01730 arXiv:2612.01731']:
            evidence.check_projects(CONFIG, [row], lambda _: data)
            self.assertEqual(row['teams'], {})
        evidence.check_projects(CONFIG, [row], lambda _: b'https://arxiv.org/pdf/2612.01730v2')
        self.assertEqual(row['teams'], {'Xiaomi Robotics': url})

    def test_metadata_cannot_request_external_hosts(self):
        for host in ('robotics.xiaomi.com.other.net', 'robotics.xiaomi.com@other.net', '127.0.0.1'):
            self.assertIsNone(evidence.official_project(CONFIG, 'https://' + host + '/project'))
        self.assertIsNone(evidence.official_project(CONFIG, 'https://github.com/NVlabs-fake/demo'))
        self.assertEqual(evidence.official_project(CONFIG, 'https://github.com/NVlabs/demo')[0], 'NVIDIA')

    def test_author_checks_are_cached_per_version(self):
        row = paper()
        fetch = Mock(return_value=b'<div class="ltx_authors">University</div>')
        evidence.check_authors(CONFIG, [row], fetch)
        merged = radar.merge_paper(row, paper())
        evidence.check_authors(CONFIG, [merged], fetch)
        self.assertEqual(fetch.call_count, 1)
        merged['version'] = 2
        evidence.check_authors(CONFIG, [merged], fetch)
        self.assertEqual(fetch.call_count, 2)

    def test_github_owner_fork_dates_and_domain_filter(self):
        feed = dict(team='Unitree', adapter='github', account='unitreerobotics')
        repo = dict(full_name='unitreerobotics/robot-learning', created_at='2026-12-14T23:10:00Z')
        entries = [repo, dict(repo, fork=True), dict(repo, full_name='other/robot'),
                   dict(repo, created_at='2025-04-06T00:00:00Z'), dict(repo, full_name='unitreerobotics/wifi')]
        client = Mock()
        client.get.return_value = json.dumps(entries)
        rows = []
        radar.official_news(client, feed, TODAY, rows)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['date'], '2026-12-15')
        self.assertEqual(rows[0]['kind'], 'GitHub 仓库创建')

    def test_models_are_labeled_and_bound_to_owner(self):
        feed = dict(team='Xiaomi Robotics', adapter='models', account='XiaomiRobotics')
        client = Mock()
        client.get.return_value = json.dumps([
            dict(id=owner + '/U1', createdAt='2026-12-01T02:00:00Z')
            for owner in ['XiaomiRobotics', 'other']
        ])
        rows = []
        radar.official_news(client, feed, TODAY, rows)
        self.assertEqual([row['url'] for row in rows], ['https://huggingface.co/XiaomiRobotics/U1'])
        self.assertEqual(rows[0]['kind'], '模型仓库创建')


class RecoveryTests(TestCase):
    @patch('radar.time.sleep')
    @patch('radar.urlopen')
    def test_retry_only_transient_429(self, open_url, sleep):
        def limited(reason):
            return HTTPError('url', 429, 'limited', {'Retry-After': '5'},
                             BytesIO(json.dumps(dict(reason=reason)).encode()))
        open_url.side_effect = [limited('requests_per_second'), BytesIO(b'{}')]
        self.assertEqual(radar.Client().get(radar.OPENALEX), b'{}')
        sleep.assert_called_once_with(5)
        open_url.side_effect = limited('daily_budget')
        with self.assertRaisesRegex(ValueError, '当日额度'):
            radar.Client().get(radar.OPENALEX)
        self.assertEqual(open_url.call_count, 3)

    @patch('radar.parse_arxiv')
    def test_short_page_resumes_at_received_count(self, parse):
        parse.side_effect = [([paper()], 4, 3), ([], 4, 1)]
        client = Mock()
        radar.arxiv_window(client, CONFIG, TODAY, TODAY, [])
        self.assertEqual([args.args[1]['start'] for args in client.get.call_args_list], [0, 3])

    @patch('radar.parse_arxiv')
    def test_oversized_window_is_split_by_day(self, parse):
        parse.side_effect = [([], 1700, 150), ([], 1, 1), ([], 1, 1)]
        client = Mock()
        radar.arxiv_window(client, CONFIG, date(2026,12,15), TODAY, [])
        bounds = [args.args[1]['search_query'].split('submittedDate:')[1] for args in client.get.call_args_list]
        self.assertEqual(bounds[1:], ['[202612160000 TO 202612162359]', '[202612150000 TO 202612152359]'])

    @patch('radar.openalex_papers')
    @patch('radar.arxiv_papers')
    def test_failed_run_preserved_then_recovered(self, arxiv, openalex):
        old = {'as_of': '2026-12-01', 'window_start': '2026-11-18', 'sources': {'arXiv': {'state': 'partial'}},
               'papers': [paper()], 'news': []}
        config = {**CONFIG, 'news': []}
        client = Mock()
        client.get.return_value = b'<div class="ltx_authors"></div>'
        arxiv.side_effect = [ValueError('503'), ValueError('503'), ValueError('503'), None]
        with contextlib.redirect_stderr(StringIO()):
            failed = radar.collect(config, old, TODAY, TODAY, client)
            recovered = radar.collect(config, failed, TODAY, TODAY, client)
        self.assertEqual(failed['arxiv_pending_from'], '2026-11-18')
        self.assertEqual(len(failed['papers']), 1)
        self.assertTrue(recovered['sources']['arXiv']['retried'])
        self.assertNotIn('arxiv_pending_from', recovered)
        self.assertEqual(recovered['arxiv_last_success'], str(TODAY))
        self.assertEqual(arxiv.call_args.args[2], date(2026,11,18))

    def test_primary_outage_persists_then_signals_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data').mkdir()
            (root / 'sources.json').write_text(json.dumps(CONFIG))
            (root / 'data/curated.json').write_text(json.dumps(CONFIG['curated']))
            path = root / 'data/catalog.json'
            catalog = dict(as_of=str(TODAY), papers=[paper()], news=[], arxiv_pending_from='2026-12-03',
                           sources={'arXiv': {'state':'error','count':0}, 'OpenAlex': {'state':'ok','count':1}})
            with patch.object(radar, 'ROOT', root), patch.object(radar, 'CATALOG', path), \
                    patch.object(radar, 'collect', return_value=catalog), patch('sys.argv', ['radar.py']), \
                    contextlib.redirect_stderr(StringIO()), self.assertRaises(SystemExit) as failure:
                radar.main()
            self.assertEqual(failure.exception.code, 2)
            self.assertEqual(radar.read_json(path), catalog)
            self.assertIn('采集未完成', (root / 'README.md').read_text())

    def test_backup_retries_failed_sources_and_skips_healthy_day(self):
        today = datetime.now(radar.BEIJING).date().isoformat()
        data = {'arxiv_last_success': today, 'sources': {'arXiv': {'state':'ok'}}}
        self.assertTrue(radar.updated_today(data))
        data['sources']['OpenAlex'] = {'state':'error'}
        self.assertFalse(radar.updated_today(data))
