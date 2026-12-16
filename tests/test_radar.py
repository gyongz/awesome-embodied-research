import json
from datetime import date
from pathlib import Path
import unittest
from unittest.mock import patch

import radar

CONFIG = json.loads((Path(__file__).parents[1] / 'sources.json').read_text())


class RadarTests(unittest.TestCase):
    def test_paper_version_preserves_older_evidence_on_new_collection(self):
        older = {'version': 1, 'teams': {'NVIDIA': 'https://openalex.org/W1'}, 'links': {'项目': 'https://example.com'}}
        newer = {'version': 2, 'teams': {}, 'links': {}, 'title': 'Revised'}
        self.assertEqual(radar.merge_paper(older, newer), radar.merge_paper(newer, older))
        self.assertEqual(radar.merge_paper(older, newer), {**newer, 'teams': older['teams'], 'links': older['links']})

    def test_attribution_requires_affiliation_or_institution_id(self):
        url = 'https://openalex.org/W1'
        self.assertEqual(radar.team_evidence(CONFIG, ['A NVIDIA-funded workshop'], url), {})
        self.assertEqual(radar.team_evidence(CONFIG, ['NVIDIA, USA'], url), {'NVIDIA': url})
        self.assertEqual(radar.team_evidence(CONFIG, [], url, ['I4405256866']), {'ByteDance': url})
        self.assertEqual(radar.team_evidence(CONFIG, ['ByteDance Seed'], url, ['I4405256866']), {'ByteDance Seed': url})

    def test_driving_only_and_ambiguous_generic_terms_are_filtered(self):
        self.assertEqual(radar.topic_tags(CONFIG, 'VLA for autonomous driving', 'A vision-language-action robot policy.'), [])
        self.assertEqual(radar.topic_tags(CONFIG, 'Simulation of turbulent flow', 'We introduce a synthetic dataset.'), [])
        self.assertIn('机器人基础模型 / VLA', radar.topic_tags(CONFIG, 'A vision-language-action model', 'It controls a robot.'))

    def test_collection_retains_history_and_partial_results_on_failure(self):
        previous = {'id': 'arxiv:2611.10000', 'date': '2026-11-23', 'version': 1, 'teams': {}, 'links': {}}
        recent = {**previous, 'id': 'arxiv:2611.30000', 'date': '2026-11-28'}
        config = {**CONFIG, 'news': []}

        def partially_collect(client, config, first, today, papers):
            papers.append(recent)
            raise ValueError('upstream interrupted')

        with patch.object(radar, 'arxiv_papers', partially_collect), patch.object(
            radar, 'openalex_papers', side_effect=ValueError('unavailable')
        ):
            catalog = radar.collect(config, {'papers': [previous], 'news': []}, date(2026, 11, 18), date(2026, 12, 1), None)
        self.assertEqual(catalog['papers'], [{**recent, 'first_seen': '2026-12-01'}, previous])
        self.assertEqual(catalog['sources']['arXiv']['state'], 'partial')
        self.assertEqual(catalog['sources']['OpenAlex']['state'], 'error')

    def test_unrelated_doi_does_not_become_an_arxiv_id(self):
        self.assertEqual(radar.paper_id('https://doi.org/10.1234/2611.01234'), ('', 0))
        self.assertEqual(radar.paper_id('https://doi.org/10.48550/arXiv.2611.01234'), ('2611.01234', 1))
        self.assertEqual(radar.paper_id('http://arxiv.org/abs/2611.01234v2'), ('2611.01234', 2))


if __name__ == '__main__':
    unittest.main()
