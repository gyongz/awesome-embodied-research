"""Collect public embodied robotics research and generate the GitHub catalogue."""

import argparse
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import gzip
import html
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / 'data/catalog.json'
ARXIV = 'https://export.arxiv.org/api/query'
OPENALEX = 'https://api.openalex.org/works'
ATOM = '{http://www.w3.org/2005/Atom}'
ARXIV_NS = '{http://arxiv.org/schemas/atom}'
OPENSEARCH = '{http://a9.com/-/spec/opensearch/1.1/}'
BEIJING = timezone(timedelta(hours=8))
ARXIV_ID = re.compile(r'\b(\d{4}\.\d{4,5})(?:v(\d+))?(?:\.pdf)?/?$')
ARXIV_QUERY = (
    'cat:cs.RO OR ((cat:cs.AI OR cat:cs.CV OR cat:cs.LG) AND ('
    'all:"vision-language-action" OR all:"world-action model" OR all:"robot learning" '
    'OR all:"embodied intelligence" OR all:"embodied AI" OR all:"embodied navigation" '
    'OR all:"vision-language navigation" OR all:"robot manipulation" OR all:"humanoid robot"))'
)
ROBOTICS = re.compile(
    r'\b(?:robot\w*|humanoid\w*|quadrupe\w*|embodied (?:ai|agents?|intelligence|navigation|reasoning|foundation)|'
    r'vision language navigation|objectnav|loco manipulation|physical ai|gr00t\w*|helix)\b'
)
DRIVING = re.compile(
    r'\b(?:autonomous driving|self driving|driverless|autonomous vehicle\w*|autonomous racing|'
    r'road vehicles?|road traffic|vehicle dynamics|end to end driving)\b'
)
ROBOT_DOMAIN = re.compile(
    r'\b(?:robot\w*|humanoid\w*|quadrupe\w*|embodied|vision language action|objectnav|'
    r'vision language navigation|bimanual|loco manipulation|dexterous|teleoperation|'
    r'legged|grasping|gripper\w*|end effectors?|manipulators?)\b'
)
ROBOT_TASKS = re.compile(
    r'\b(?:manipulation|humanoid\w*|grasping|robot learning|robot navigation|locomotion|'
    r'quadruped\w*|embodied navigation|bimanual|robot control)\b'
)
URLS = re.compile(r'''https?://[^\s<>"'{}\\]+''')
COLLECTION_ERRORS = (ValueError, KeyError, OSError, ET.ParseError)
PAPER_TYPES = {'article', 'preprint', 'proceedings-article', 'journal-article', 'posted-content'}


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def atomic_write(path, contents):
    with tempfile.NamedTemporaryFile(
        mode='w', encoding='utf-8', dir=path.parent, delete=False
    ) as stream:
        staged = Path(stream.name)
        stream.write(contents)
    try:
        staged.chmod(0o644)
        staged.replace(path)
    finally:
        staged.unlink(missing_ok=True)


def text(value):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', value or '')).split())


def normalized(value):
    return re.sub(r'[\W_]+', ' ', value.casefold()).strip()


def safe_url(value):
    if not isinstance(value, str) or re.search(r'[\s<>"\\|]', value):
        return ''
    try:
        parts = urlsplit(value)
        if parts.scheme in ('http', 'https') and parts.hostname and not parts.username and not parts.password:
            return parts.geturl()
    except ValueError:
        pass
    return ''


def paper_id(url):
    parts = urlsplit(url)
    path = parts.path
    is_arxiv_page = parts.hostname in {'arxiv.org', 'www.arxiv.org', 'export.arxiv.org'} and path.startswith(
        ('/abs/', '/pdf/', '/html/')
    )
    is_arxiv_doi = parts.hostname == 'doi.org' and path.casefold().startswith('/10.48550/arxiv.')
    if is_arxiv_page or is_arxiv_doi:
        match = ARXIV_ID.search(path)
        if match:
            return match[1], int(match[2] or 1)
    return '', 0


def topic_tags(config, title, summary, robotics_category=False):
    heading = normalized(title)
    opening = normalized(summary[:480])
    combined = f'{heading} {normalized(summary)}'
    if DRIVING.search(heading) and not ROBOT_TASKS.search(heading):
        return []
    if not ROBOT_DOMAIN.search(f'{heading} {opening}') and not (
        robotics_category and ROBOT_TASKS.search(combined)
    ):
        return []
    tags = [
        track for track, terms in config['tracks'].items()
        if any(re.search(r'\b' + re.escape(term) + r'(?:s|es)?\b', combined) for term in terms)
    ]
    # A keyword in the title is a better primary category than a passing
    # reference in the abstract. Keep the other matches as secondary labels.
    return sorted(tags, key=lambda track: not any(
        re.search(r'\b' + re.escape(term) + r'(?:s|es)?\b', heading)
        for term in config['tracks'][track]
    ))


def team_evidence(config, affiliations, evidence_url, institution_ids=()):
    # Match an affiliation segment, so citations, mentioned robots and e.g. a
    # company-funded lab in the abstract never become company authorships.
    segments = {
        normalized(segment)
        for affiliation in affiliations
        for segment in re.split(r'[,;|/()]', affiliation)
    }
    matches = {}
    for name, team in config['teams'].items():
        if segments.intersection(map(normalized, team['aliases'])) or set(
            team.get('openalex', ())
        ).intersection(institution_ids):
            matches[name] = evidence_url
    return matches


def paper_links(summary, comments):
    links = {}
    for possible in URLS.findall(f'{comments} {summary}'):
        url = safe_url(possible.rstrip('.,;:]})'))
        if url and (parts := urlsplit(url)).hostname.endswith('.'):
            url = parts._replace(netloc=parts.netloc.rstrip('.')).geturl()
        if not url:
            continue
        host, path = urlsplit(url).netloc.lower(), urlsplit(url).path.strip('/')
        if host == 'github.com' and len(path.split('/')) >= 2 and not path.endswith('.io'):
            links.setdefault('代码线索', url)
        elif host == 'huggingface.co' and path.startswith('datasets/'):
            links.setdefault('数据线索', url)
        elif host not in {'arxiv.org', 'doi.org'}:
            links.setdefault('关联链接', url)
    return links


class Client:
    def __init__(self):
        self.arxiv_request = None

    def get(self, endpoint, params=None):
        url = endpoint + ('?' + urlencode(params) if params else '')
        for attempt in range(3):
            if endpoint == ARXIV:
                if self.arxiv_request is not None:
                    time.sleep(max(0, 3.2 - (time.monotonic() - self.arxiv_request)))
                self.arxiv_request = time.monotonic()
            try:
                request = Request(url, headers={
                    'User-Agent': 'EmbodiedResearchRadar/1.0',
                    'Accept-Encoding': 'identity',
                })
                with urlopen(request, timeout=20) as response:
                    data = response.read()
                    if data.startswith(b'\x1f\x8b'):
                        return gzip.decompress(data)
                    return data
            except HTTPError as error:
                if error.code not in {429, 500, 502, 503, 504} or attempt == 2:
                    raise ValueError(f'HTTP {error.code}') from None
                # OpenAlex has a small shared daily quota without a key.
                if endpoint == OPENALEX and error.code == 429:
                    raise ValueError('HTTP 429，OpenAlex 额度已达上限') from None
                retry = error.headers.get('Retry-After', '')
                if retry.isdecimal() and int(retry) > 30:
                    raise ValueError(f'HTTP {error.code}，来源要求稍后重试') from None
                time.sleep(max(2 ** attempt, int(retry) if retry.isdecimal() else 0))
            except (URLError, TimeoutError):
                if attempt == 2:
                    raise ValueError('连接失败或超时') from None
                time.sleep(2 ** attempt)


def parse_arxiv(blob, config):
    root = ET.fromstring(blob)
    total = root.findtext(OPENSEARCH + 'totalResults')
    if root.tag != ATOM + 'feed' or total is None:
        raise ValueError('arXiv 未返回预期的 Atom 搜索结果')
    rows = []
    for entry in root.findall(ATOM + 'entry'):
        raw_url = entry.findtext(ATOM + 'id', '')
        ident, version = paper_id(raw_url)
        if not ident:
            raise ValueError('arXiv 返回无法识别的论文编号或错误条目')
        url = f'https://arxiv.org/abs/{ident}'
        title = text(entry.findtext(ATOM + 'title'))
        summary = text(entry.findtext(ATOM + 'summary'))
        categories = {node.get('term') for node in entry.findall(ATOM + 'category')}
        tags = topic_tags(config, title, summary, 'cs.RO' in categories)
        if not tags:
            continue
        authors = entry.findall(ATOM + 'author')
        affiliations = [
            field.text for author in authors for field in author.findall(ARXIV_NS + 'affiliation')
            if field.text
        ]
        rows.append({
            'id': f'arxiv:{ident}', 'version': version, 'url': url, 'title': title,
            'date': str(date.fromisoformat(entry.findtext(ATOM + 'published', '')[:10])),
            'authors': [text(author.findtext(ATOM + 'name')) for author in authors],
            'tracks': tags, 'teams': team_evidence(config, affiliations, url),
            'links': paper_links(summary, text(entry.findtext(ARXIV_NS + 'comment'))),
            'source': 'arXiv',
        })
    return rows, int(total), len(root.findall(ATOM + 'entry'))


def arxiv_papers(client, config, first, today, papers):
    query = (
        f'({ARXIV_QUERY}) AND submittedDate:'
        f'[{first:%Y%m%d}0000 TO {today:%Y%m%d}2359]'
    )
    count = 0
    for start in range(0, 1500, 150):
        rows, total, received = parse_arxiv(client.get(ARXIV, {
            'search_query': query, 'start': start, 'max_results': 150,
            'sortBy': 'submittedDate', 'sortOrder': 'descending',
        }), config)
        papers.extend(row for row in rows if str(first) <= row['date'] <= str(today))
        count += received
        if count >= total:
            break
        if not received:
            raise ValueError('arXiv 分页提前结束，已保留取得的结果')
    else:
        raise ValueError('arXiv 本轮达到 1500 条上限，请缩短 --days 后补抓')

    # Include reviewed papers on a fresh checkout even if outside the rolling window.
    known = {row['id'] for row in papers}
    missing = [key for key in config['curated']['papers'] if f'arxiv:{key}' not in known]
    if missing:
        rows, _, _ = parse_arxiv(client.get(ARXIV, {
            'id_list': ','.join(missing), 'max_results': len(missing),
        }), config)
        papers.extend(row for row in rows if row['date'] <= str(today))


def openalex_papers(client, config, first, today, papers):
    ids = [value for team in config['teams'].values() for value in team.get('openalex', ())]
    if not ids:
        return
    key = os.environ.get('OPENALEX_API_KEY', '')
    params = {
        'filter': f'institutions.id:{"|".join(ids)},from_publication_date:{first},to_publication_date:{today}',
        'search': 'robotics', 'sort': 'publication_date:desc', 'per_page': 200,
        'select': 'id,display_name,doi,publication_date,type,authorships,locations,primary_location,abstract_inverted_index',
        'cursor': '*',
    }
    if key:
        params['api_key'] = key
    for _ in range(5 if key else 1):
        feed = json.loads(client.get(OPENALEX, params))
        for work in feed['results']:
            row = openalex_paper(config, work)
            if row and str(first) <= row['date'] <= str(today):
                papers.append(row)
        cursor = feed['meta'].get('next_cursor')
        if not cursor or len(feed['results']) < params['per_page']:
            return
        params['cursor'] = cursor
    raise ValueError('达到 OpenAlex 请求上限，已保留取得的结果')


def openalex_paper(config, work):
    if work.get('type') not in PAPER_TYPES:
        return None
    title = work.get('display_name') or ''
    positions = sorted(
        (index, word) for word, indexes in (work.get('abstract_inverted_index') or {}).items()
        for index in indexes
    )
    summary = ' '.join(word for _, word in positions)
    tags = topic_tags(config, title, summary)
    if not tags:
        return None
    evidence = safe_url(work['id'])
    affiliations = [value for author in work['authorships'] for value in author.get('raw_affiliation_strings', [])]
    ids = {
        institution['id'].rsplit('/', 1)[-1] for author in work['authorships']
        for institution in author.get('institutions', [])
    }
    teams = team_evidence(config, affiliations, evidence, ids)
    if not teams:
        return None
    doi = safe_url(work.get('doi'))
    locations = [safe_url(location.get('landing_page_url')) for location in work.get('locations') or []]
    # Only use arXiv identity when it is explicitly attached to this work.
    ident = next((value for link in [doi, *locations] if (value := paper_id(link)[0])), '')
    url = f'https://arxiv.org/abs/{ident}' if ident else doi or safe_url(
        (work.get('primary_location') or {}).get('landing_page_url')
    ) or evidence
    record_id = f'arxiv:{ident}' if ident else f'doi:{urlsplit(doi).path[1:].lower()}' if doi else evidence
    return {
        'id': record_id, 'version': 0, 'url': url, 'title': title,
        'date': str(date.fromisoformat(work['publication_date'])),
        'authors': [author['author']['display_name'] for author in work['authorships'] if author.get('author')],
        'tracks': tags, 'teams': teams, 'links': {'出版页': doi} if doi and doi != url and not paper_id(doi)[0] else {},
        'source': 'OpenAlex',
    }


def publication_day(timestamp):
    return timestamp.astimezone(BEIJING).date().isoformat()


def news_feed(blob):
    root = ET.fromstring(blob)
    if root.tag == 'rss' and root.find('channel') is not None:
        for item in root.findall('./channel/item'):
            yield (
                item.findtext('title'), item.findtext('link'),
                publication_day(parsedate_to_datetime(item.findtext('pubDate', ''))),
                item.findtext('description'),
            )
    elif root.tag == ATOM + 'feed':
        for item in root.findall(ATOM + 'entry'):
            link = item.find(f'{ATOM}link[@rel="alternate"]')
            yield (
                item.findtext(ATOM + 'title'), link.get('href', '') if link is not None else '',
                publication_day(datetime.fromisoformat(item.findtext(ATOM + 'published', '').replace('Z', '+00:00'))),
                item.findtext(ATOM + 'summary'),
            )
    else:
        raise ValueError('官方订阅未返回 RSS 或 Atom')


def figure_index(blob):
    page = blob.decode()
    articles = re.findall(r'<a class="article-list-item" href="([^"]+)">(.*?)</a>', page, re.S)
    if not articles:
        raise ValueError('Figure 新闻页未返回预期的文章列表')
    for path, markup in articles:
        published = re.search(r'<time\b[^>]*\bdatetime="([^"]+)"', markup, re.I)
        heading = re.search(r'<h[1-6][^>]*\barticle-list-item__heading[^>]*>(.*?)</h[1-6]>', markup, re.S)
        if published and heading:
            yield heading[1], urljoin('https://www.figure.ai/', path), str(date.fromisoformat(published[1][:10])), ''


def official_news(client, feed, today, news):
    blob = client.get(feed['url'])
    items = news_feed(blob) if feed['adapter'] == 'feed' else figure_index(blob)
    for title, url, published, summary in items:
        title, url, summary = text(title), safe_url(url), text(summary)
        heading = normalized(title)
        if not url or not (str(today - timedelta(days=119)) <= published <= str(today)):
            continue
        if re.search(r'\b(?:appoints?|strategic partnership|funding|signs? .* partnership)\b', heading):
            continue
        if feed['adapter'] == 'figure':
            relevant = re.search(r'\b(?:helix|introducing index|training|research|dexterous)\b', heading)
        else:
            relevant = ROBOTICS.search(heading) or (
                ROBOTICS.search(normalized(summary)) and re.search(
                    r'\b(?:simulation|model|control|train\w*|policy|policies|data|navigation)\b', heading
                )
            )
        if not relevant:
            continue
        news.append({
            'date': published, 'team': feed['team'], 'kind': '官方动态',
            'title': title, 'url': url,
        })


def merge_paper(old, new):
    if not old:
        return new
    best, other = (new, old) if new['version'] >= old['version'] else (old, new)
    return {
        **best, 'teams': {**other['teams'], **best['teams']},
        'links': {**other['links'], **best['links']},
    }


def collect(config, catalog, first, today, client):
    papers = {row['id']: row for row in catalog['papers']}
    news = {row['url']: row for row in catalog['news']}
    status = {}

    def run_source(name, update, rows):
        try:
            update(rows)
            status[name] = {'state': 'ok', 'count': len(rows)}
        except COLLECTION_ERRORS as error:
            status[name] = {'state': 'partial' if rows else 'error', 'count': len(rows), 'error': str(error)[:180]}
        print(f'{name}: {status[name]}', file=sys.stderr)

    for name, fetch in [('arXiv', arxiv_papers), ('OpenAlex', openalex_papers)]:
        rows = []
        run_source(name, lambda result: fetch(client, config, first, today, result), rows)
        for row in rows:
            papers[row['id']] = merge_paper(papers.get(row['id']), row)

    for feed in config['news']:
        rows = []
        run_source(feed['team'] + ' 官方动态', lambda result: official_news(client, feed, today, result), rows)
        news.update((row['url'], row) for row in rows)

    return {
        'as_of': str(today), 'window_start': str(first), 'sources': status,
        'papers': sorted(papers.values(), key=lambda row: (row['date'], row['id']), reverse=True),
        'news': sorted(news.values(), key=lambda row: (row['date'], row['url']), reverse=True),
    }


def apply_curation(config, catalog):
    curated = config['curated']
    excluded = {f'arxiv:{key}' for key in curated['exclude_papers']}
    papers = []
    for row in catalog['papers']:
        if row['id'] in excluded:
            continue
        override = curated['papers'].get(row['id'].removeprefix('arxiv:'), {})
        papers.append({
            **row, 'teams': {**row['teams'], **override.get('teams', {})},
            'links': {**row['links'], **override.get('links', {})},
        })
    news = {row['url']: row for row in catalog['news']}
    news.update((row['url'], row) for row in curated['news'] if row['date'] <= catalog['as_of'])
    return papers, sorted(news.values(), key=lambda row: (row['date'], row['url']), reverse=True)


def cell(value):
    value = html.escape(str(value), quote=False).replace('\n', ' ')
    return re.sub(r'([\\|\[\]*_\x60~])', r'\\\1', value)


def link(label, url):
    return f'[{cell(label)}](<{url.replace("<", "%3C").replace(">", "%3E")}>)' if safe_url(url) else cell(label)


def table(headers, rows):
    return '\n'.join(
        ['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |']
        + ['| ' + ' | '.join(row) + ' |' for row in rows]
    )


def paper_table(rows):
    return table(['日期', '论文', '方向', '机构证据', '关联链接'], (
        [
            row['date'], link(row['title'], row['url']), '、'.join(map(cell, row['tracks'])),
            '、'.join(link(name, url) for name, url in row['teams'].items()) or '—',
            ' · '.join(link(name, url) for name, url in row['links'].items()) or '—',
        ]
        for row in rows
    ))


def news_table(rows):
    return table(['发布日期', '团队', '类型', '动态'], (
        [
            row['date'], cell(row['team']), cell(row['kind']), ' · '.join(filter(None, [
                link(row['title'], row['url']), cell(row.get('note', '')),
                *(link(name, url) for name, url in row.get('links', {}).items()),
            ])),
        ]
        for row in rows
    ))


def render(config, catalog):
    papers, news = apply_curation(config, catalog)
    industry = [row for row in papers if row['teams']]
    report = [
        '# 具身研究雷达',
        '跟踪具身智能与机器人学习的新论文、厂商技术报告和开源发布。',
        f'最新采集 **{catalog["as_of"]}** · 论文 **{len(papers)}** 篇 · 有关注机构署名线索 **{len(industry)}** 篇 · 官方动态 **{len(news)}** 条',
        '[完整论文目录](PAPERS.md) · [采集记录与原始目录](data/catalog.json) · [运行与维护](GUIDE.md)',
        '## 最近的团队动态', news_table(news[:14]),
        '## 最近的产业研究论文', paper_table(industry[:15]),
        '机构链接指向论文署名、OpenAlex 的作者机构记录或团队发布页。联合署名按实际证据标注。',
        '## 最新论文', paper_table(papers[:20]),
        '## 数据集与评测',
        '\n'.join(f'- {cell(note)}。{link(name, url)}' for name, note, url in config['resources']),
        '## 关注团队',
        ' · '.join(map(cell, config['teams'])),
        '## 本轮采集状态',
        table(['来源', '结果', '匹配条目'], (
            [cell(name), {'ok': '成功', 'partial': '部分完成', 'error': '失败'}[status['state']]
             + (f'（{cell(status["error"])}）' if status.get('error') else ''), str(status['count'])]
            for name, status in catalog['sources'].items()
        )),
        '各来源匹配数在去重前统计。自动分类基于标题和摘要，关联链接由论文元数据提取。',
    ]
    archive = [
        '# 具身研究论文目录',
        f'[返回首页](README.md) · 共 {len(papers)} 篇，按论文日期倒序。标签可重叠。',
    ]
    groups = {track: [] for track in config['tracks']}
    for row in papers:
        track = next((tag for tag in row['tracks'] if tag in groups), '其他')
        groups.setdefault(track, []).append(row)
    for track, rows in groups.items():
        if not rows:
            continue
        archive.extend([f'## {track}（{len(rows)} 篇）', paper_table(rows)])
    archive.extend(['## 官方动态归档', news_table(news)])
    atomic_write(ROOT / 'README.md', '\n\n'.join(report) + '\n')
    atomic_write(ROOT / 'PAPERS.md', '\n\n'.join(archive) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--days', type=int, default=14, help='按首发日期查询的天数，含当日')
    parser.add_argument('--render-only', action='store_true', help='从已保存的数据重建目录')
    args = parser.parse_args()
    if not 1 <= args.days <= 180:
        parser.error('--days 必须在 1 到 180 之间')

    config = read_json(ROOT / 'sources.json')
    config['curated'] = read_json(ROOT / 'data/curated.json')
    catalog = read_json(CATALOG) if CATALOG.exists() else {'papers': [], 'news': []}
    if not args.render_only:
        today = datetime.now(BEIJING).date()
        catalog = collect(config, catalog, today - timedelta(days=args.days - 1), today, Client())
        if not catalog['papers'] and all(catalog['sources'][source]['state'] == 'error' for source in ('arXiv', 'OpenAlex')):
            parser.exit(1, '论文来源均不可用，且当前无历史论文。\n')
        atomic_write(CATALOG, json.dumps(catalog, ensure_ascii=False, indent=2) + '\n')
    elif 'as_of' not in catalog:
        parser.error('请先运行采集，生成 data/catalog.json')
    render(config, catalog)
    if not args.render_only and any(
        status['state'] != 'ok' for status in catalog['sources'].values()
    ):
        print('部分来源存在异常，已保存现有记录和本轮可用结果。', file=sys.stderr)


if __name__ == '__main__':
    main()
