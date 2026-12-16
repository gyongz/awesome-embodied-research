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
from urllib.error import HTTPError
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener, urlopen
from http.client import HTTPException

from evidence import check_authors, check_projects
import readings
import benchmarks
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
COLLECTION_ERRORS = (ValueError, KeyError, OSError, HTTPException, ET.ParseError)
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
    if re.search(r'\bdriving (?:vlas?|vision language action|action models?|decisions?|models?)\b|'
                 r'\b(?:automated|agentic|generative) driving\b', heading) and not ROBOT_TASKS.search(heading):
        return ['自动驾驶（相邻方向）'] if ROBOT_DOMAIN.search(combined) else []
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
    if 'ByteDance Seed' in matches:
        matches.pop('ByteDance', None)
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
        elif host == 'huggingface.co' and len(path.split('/')) >= 2 and not path.startswith(('spaces/', 'papers/', 'collections/', 'blog/')):
            links.setdefault('模型线索', url)
        elif host not in {'arxiv.org', 'doi.org'}:
            links.setdefault('关联链接', url)
    return links


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


class Client:
    def __init__(self):
        self.arxiv_request = None

    def project(self, endpoint):
        return self.get(endpoint, restricted=True)

    def get(self, endpoint, params=None, restricted=False):
        url = endpoint + ('?' + urlencode(params) if params else '')
        arxiv = endpoint == ARXIV or endpoint.startswith('https://arxiv.org/')
        # Only attach the job token to a fixed GitHub API endpoint. Never forward it.
        github_org = re.fullmatch(r'https://api\.github\.com/orgs/[A-Za-z0-9-]+/repos', endpoint)
        attempts = 2 if restricted else 3
        for attempt in range(attempts):
            if arxiv:
                if self.arxiv_request is not None:
                    time.sleep(max(0, 3.2 - (time.monotonic() - self.arxiv_request)))
                self.arxiv_request = time.monotonic()
            try:
                request = Request(url, headers={
                    'User-Agent': 'EmbodiedResearchRadar/1.0',
                    'Accept-Encoding': 'identity',
                })
                if github_org and os.environ.get('RADAR_GITHUB_TOKEN'):
                    request.add_unredirected_header('Authorization', 'Bearer ' + os.environ['RADAR_GITHUB_TOKEN'])
                opener = build_opener(NoRedirect).open if restricted or github_org else urlopen
                with opener(request, timeout=35 if endpoint == ARXIV else 12) as response:
                    data = response.read(4_000_000) if restricted else response.read()
                    if data.startswith(b'\x1f\x8b'):
                        return gzip.decompress(data)
                    return data
            except HTTPError as error:
                if github_org and error.code == 403 and error.headers.get('X-RateLimit-Remaining') == '0':
                    raise ValueError('HTTP 403，GitHub API 本轮额度已用完') from None
                if endpoint == OPENALEX and error.code == 429:
                    try:
                        reason = json.loads(error.read(8192)).get('reason')
                    except (ValueError, AttributeError):
                        reason = None
                    if reason == 'daily_budget':
                        raise ValueError('HTTP 429，OpenAlex 当日额度已用完') from None
                if error.code not in {429, 500, 502, 503, 504} or attempt == attempts - 1:
                    raise ValueError(f'HTTP {error.code}') from None
                retry = error.headers.get('Retry-After', '')
                if retry.isdecimal() and int(retry) > 30:
                    raise ValueError(f'HTTP {error.code}，来源要求稍后重试') from None
                time.sleep(max(3 ** (attempt + 1), int(retry) if retry.isdecimal() else 0))
            except (OSError, HTTPException, EOFError):
                if attempt == attempts - 1:
                    raise ValueError('连接失败或超时') from None
                time.sleep(3 ** (attempt + 1))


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
            **benchmarks.mentions(config.get('resource_patterns', {}), title, summary),
            'source': 'arXiv', 'reading': {**readings.extract(summary), 'version': version},
        })
    return rows, int(total), len(root.findall(ATOM + 'entry'))


def arxiv_window(client, config, first, last, papers):
    query = (
        f'({ARXIV_QUERY}) AND submittedDate:'
        f'[{first:%Y%m%d}0000 TO {last:%Y%m%d}2359]'
    )
    start = 0
    while start < 1500:
        rows, total, received = parse_arxiv(client.get(ARXIV, {
            'search_query': query, 'start': start, 'max_results': 150,
            'sortBy': 'submittedDate', 'sortOrder': 'descending',
        }), config)
        if total > 1500 and first < last:
            middle = first + (last - first) // 2
            arxiv_window(client, config, middle + timedelta(days=1), last, papers)
            arxiv_window(client, config, first, middle, papers)
            return
        papers.extend(row for row in rows if str(first) <= row['date'] <= str(last))
        start += received
        if start >= total:
            return
        if not received:
            raise ValueError('arXiv 分页提前结束')
    raise ValueError('arXiv 单日超过检索上限')


def arxiv_papers(client, config, first, today, papers):
    last = today
    while last >= first:
        start = max(first, last - timedelta(days=13))
        arxiv_window(client, config, start, last, papers)
        last = start - timedelta(days=1)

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
    for page in range(5 if key else 1):
        feed = json.loads(client.get(OPENALEX, params))
        for work in feed['results']:
            row = openalex_paper(config, work)
            if row and str(first) <= row['date'] <= str(today):
                papers.append(row)
        cursor = feed['meta'].get('next_cursor')
        if not cursor or len(feed['results']) < params['per_page']:
            if feed['meta'].get('count', 0) > page * params['per_page'] + len(feed['results']):
                raise ValueError('OpenAlex 分页未完成，请检查额度和密钥')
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
        **benchmarks.mentions(config.get('resource_patterns', {}), title, summary),
        'source': 'OpenAlex', 'reading': {**readings.extract(summary), 'version': 0},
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


RESEARCH_RELEASE = re.compile(
    r'\b(?:robot\w*|humanoid\w*|gr00t\w*|embodied|lerobot\w*|manipulation|grasping|bimanual|'
    r'locomotion|teleoperation|vla\w*|dexter\w*|dexrl|dexscale|unifolm|holobrain|hwm|'
    r'openpi|wall wm|xrzero|robotwin|world action|physiomniduplex|any2act|dynamimic|mc rl)\b'
)


def official_releases(client, feed, today, news):
    account = feed['account']
    github = feed['adapter'] == 'github'
    if github:
        url = f'https://api.github.com/orgs/{account}/repos'
        params = {'sort': 'created', 'direction': 'desc', 'per_page': 100, 'type': 'sources'}
    else:
        url = 'https://huggingface.co/api/models'
        params = {'author': account, 'sort': 'createdAt', 'direction': -1, 'limit': 100}
    entries = json.loads(client.get(url, params))
    if not isinstance(entries, list):
        raise ValueError('官方发布索引格式异常')
    for item in entries:
        if item.get('fork') or item.get('private') or item.get('archived') or item.get('disabled'):
            continue
        name = item['full_name'] if github else item['id']
        owner, _, title = name.partition('/')
        if owner.casefold() != account.casefold() or not re.fullmatch(r'[\w.-]+', title):
            continue
        timestamp = item['created_at'] if github else item['createdAt']
        day = publication_day(datetime.fromisoformat(timestamp.replace('Z', '+00:00')))
        if day < str(today - timedelta(days=119)) or day > str(today):
            continue
        content = normalized(f"{title} {item.get('description') or ''}")
        if github and (not RESEARCH_RELEASE.search(content) or DRIVING.search(content)
                       or 'alpamayo' in content or title.casefold().endswith('-homepage')):
            continue
        if not github and account == 'HorizonRobotics' and not RESEARCH_RELEASE.search(content):
            continue
        host = 'github.com' if github else 'huggingface.co'
        news.append({
            'team': feed['team'], 'title': title, 'date': day,
            'kind': 'GitHub 仓库创建' if github else '模型仓库创建',
            'url': f'https://{host}/{name}',
        })


def official_news(client, feed, today, news):
    if feed['adapter'] in ('github', 'models'):
        return official_releases(client, feed, today, news)
    if feed['adapter'] not in ('feed', 'figure'):
        raise ValueError('未知动态来源')
    blob = client.get(feed['url'])
    items = news_feed(blob) if feed['adapter'] == 'feed' else figure_index(blob)
    received = 0
    for title, url, published, summary in items:
        received += 1
        title, url, summary = text(title), safe_url(url), text(summary)
        heading = normalized(title)
        if not url or not (str(today - timedelta(days=119)) <= published <= str(today)):
            continue
        if re.search(r'\b(?:appoints?|strategic partnership|funding|signs? .* partnership)\b', heading):
            continue
        if feed['adapter'] == 'figure':
            relevant = re.search(r'\b(?:helix|introducing index|training|research|dexterous)\b', heading)
        else:
            relevant = ROBOTICS.search(heading) or 'lerobot' in heading or (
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
    if not received:
        raise ValueError('新闻索引未解析出条目')


def merge_paper(old, new):
    if not old:
        return new
    best, other = (new, old) if new['version'] >= old['version'] else (old, new)
    merged = {
        **best, 'teams': {**other['teams'], **best['teams']},
        'links': {**other['links'], **best['links']},
    }
    if merged['links'].get('关联链接') and merged['links']['关联链接'] == merged['links'].get('模型线索'):
        del merged['links']['关联链接']
    # Keep cached translations through repeated collection and metadata-only updates.
    cached = old.get('reading', {})
    fresh = new.get('reading', {})
    if cached.get('original') and (not fresh.get('original') or
            cached.get('version', 0) > fresh.get('version', 0) or
            (cached.get('version') == fresh.get('version') and
             (cached.get('edited') or cached.get('original') == fresh['original']))):
        merged['reading'] = cached
    if old.get('mentions') and cached.get('version', 0) >= fresh.get('version', 0):
        merged['mentions'] = old['mentions']
    if 'first_seen' in old:
        merged['first_seen'] = old['first_seen']
    if other.get('author_check_version') == best['version']:
        merged['author_check_version'] = best['version']
    if 'ByteDance Seed' in merged['teams']:
        merged['teams'].pop('ByteDance', None)
    return merged


def collect(config, catalog, first, today, client):
    papers = {row['id']: row for row in catalog['papers']}
    news = {row['url']: row for row in catalog['news']}
    known_papers = set(papers)
    known_news = set(news)
    status = {}

    def run_source(name, update, rows):
        try:
            update(rows)
            status[name] = {'state': 'ok', 'count': len(rows)}
        except COLLECTION_ERRORS as error:
            status[name] = {'state': 'partial' if rows else 'error', 'count': len(rows), 'error': str(error)[:180]}
        print(f'{name}: {status[name]}', file=sys.stderr)

    previous = catalog.get('sources', {}).get('arXiv', {})
    pending = catalog.get('arxiv_pending_from')
    if previous.get('state') in ('partial', 'error') and not pending:
        pending = catalog.get('window_start')
    arxiv_first = min(first, date.fromisoformat(pending)) if pending else first
    if catalog.get('as_of'):
        arxiv_first = min(arxiv_first, date.fromisoformat(catalog['as_of']))
    for name, fetch, since in [('arXiv', arxiv_papers, arxiv_first), ('OpenAlex', openalex_papers, first)]:
        rows = []
        run_source(name, lambda result: fetch(client, config, since, today, result), rows)
        for row in rows:
            papers[row['id']] = merge_paper(papers.get(row['id']), row)

    for feed in config['news']:
        rows = []
        kind = {'github': 'GitHub', 'models': 'Hugging Face'}.get(feed['adapter'], '官方动态')
        run_source(f"{feed['team']} {kind}", lambda result: official_news(client, feed, today, result), rows)
        for row in rows:
            prior = news.get(row['url'], {})
            news[row['url']] = {**prior, **row}

    # Retry after collecting independent sources. Keep partial pages from both attempts.
    if client and status['arXiv']['state'] != 'ok':
        first_attempt = status['arXiv']
        rows = []
        run_source('arXiv', lambda result: arxiv_papers(client, config, arxiv_first, today, result), rows)
        status['arXiv']['retried'] = True
        if first_attempt['count'] and not rows and status['arXiv']['state'] != 'ok':
            status['arXiv'].update(state='partial', count=first_attempt['count'])
        for row in rows:
            papers[row['id']] = merge_paper(papers.get(row['id']), row)

    for key in papers.keys() - known_papers:
        papers[key]['first_seen'] = str(today)
    for key in news.keys() - known_news:
        news[key]['first_seen'] = str(today)
    ordered = sorted(papers.values(), key=lambda row: (row['date'], row['id']), reverse=True)
    if client:
        for label, check, fetch in [
            ('官方项目回链', check_projects, client.project),
            ('论文署名区', check_authors, client.get),
        ]:
            checked, hits, errors = check(config, ordered, fetch)
            status[label] = {'state': 'partial' if errors else 'ok', 'count': hits, 'checked': checked}
            if errors:
                status[label]['error'] = f'{errors} 个页面未能读取'

    recovery = {}
    if status['arXiv']['state'] != 'ok':
        recovery['arxiv_pending_from'] = str(arxiv_first)
    else:
        recovery['arxiv_last_success'] = str(today)
    if 'arxiv_last_success' not in recovery and catalog.get('arxiv_last_success'):
        recovery['arxiv_last_success'] = catalog['arxiv_last_success']
    return {
        **recovery, 'as_of': str(today), 'window_start': str(first), 'sources': status,
        'papers': ordered,
        'news': sorted(news.values(), key=lambda row: (row['date'], row['url']), reverse=True),
    }


def paper_kind(title, reading=None):
    if any(re.search(r'\b(?:this survey|we survey|this systematic review)\b', sentence, re.I)
           for sentence in (reading or {}).get('original', [])):
        return '综述'
    heading = normalized(title)
    for kind, pattern in [
        ('综述', r'\b(?:survey|systematic review|literature review|a review of)\b'),
        ('技术报告', r'\btechnical report\b'),
        ('数据集', r'\bdatasets?\b'),
        ('基准评测', r'\b(?:benchmarks?|benchmarking|evaluating)\b|\w+bench\b'),
    ]:
        if re.search(pattern, heading):
            return kind
    return ''


def apply_curation(config, catalog):
    curated = config['curated']
    excluded = {f'arxiv:{key}' for key in curated['exclude_papers']}
    papers = []
    for row in catalog['papers']:
        if row['id'] in excluded:
            continue
        override = curated['papers'].get(row['id'].removeprefix('arxiv:'), {})
        papers.append({
            **row, 'kind': paper_kind(row.get('title', ''), row.get('reading')),
            'teams': {**row['teams'], **override.get('teams', {})},
            'links': {**row['links'], **override.get('links', {})},
        })
    news = {row['url']: row for row in catalog['news']}
    for row in curated['news']:
        if row['date'] <= catalog['as_of']:
            news[row['url']] = {**news.get(row['url'], {}), **row}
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


SITE = 'https://gyongz.github.io/awesome-embodied-research/'


def daily_report(papers, news, day):
    new = [p for p in papers if p.get('first_seen') == day]
    updates = [n for n in news if n.get('first_seen') == day]
    featured = [p for p in new if p['teams']]
    counts = f"新增 {len(new)} 篇论文，其中 {len(featured)} 篇有关联机构，新增 {len(updates)} 条官方动态。"
    sections = [
        f'# 具身研究日报 · {day}', counts,
        f'[按日检索]({SITE}?tab=daily&day={day}) · [返回首页](README.md)',
        '按北京时间首次收录日统计，含补采。表中日期为论文首发、公告发布或仓库创建日期。',
        '## 重点机构论文',
    ]
    for p in featured:
        sections.append(f"### {link(p['title'], p['url'])}")
        reading = p.get('reading', {})
        lines = reading.get('zh', [])
        sections.append(' · '.join([p['date'], *[link(k, v) for k, v in p['teams'].items()],
                                    cell(p['tracks'][0]), '中文校订' if reading.get('edited') else '机器摘译' if lines else '待摘译']))
        if lines:
            sections.append(cell(lines[0]))
            if len(lines) > 1:
                sections.append('**方法与创新线索** ' + cell(lines[1]))
    if not featured:
        sections.append('本日没有新收录的机构论文。')
    sections.extend(['## 新收录的厂商动态', news_table(updates) if updates else '本日没有新收录的官方动态。',
                     '## 全部新增论文', paper_table(new) if new else '本日没有新收录的论文。'])
    return counts, '\n\n'.join(sections) + '\n'


def sync_boards(catalog, client):
    path = ROOT / 'data/boards.json'
    snapshots = benchmarks.refresh(read_json(path) if path.exists() else {}, client.get, catalog['as_of'])
    atomic_write(path, json.dumps(snapshots, ensure_ascii=False, indent=2) + '\n')
    for name, snapshot in snapshots.items():
        status = dict(state=snapshot['state'], count=sum(len(b['rows']) for b in snapshot['boards']))
        if status['state'] != 'ok':
            status.update(count=0, error=snapshot['error'] + '，上次成功 ' + snapshot.get('success', '暂无'))
        catalog['sources'][name + ' 排行榜'] = status


def research_index(root, papers):
    resources = root / 'data/resources.json'
    boards = root / 'data/boards.json'
    return (benchmarks.related(read_json(resources), papers) if resources.exists() else {},
            benchmarks.flatten(read_json(boards)) if boards.exists() else [])


def write_resources(resources, boards):
    directory = ['# 数据集与评测基准', f'[打开检索网站]({SITE}?tab=datasets) · [分项排行榜](LEADERBOARDS.md)',
                 '精选项目由维护者整理。相关论文按标题和英文摘要中的名称匹配，可能包含同名项目。使用前请查阅各项目的许可与访问要求。']
    for section, title in [('datasets', '数据集'), ('benchmarks', '评测基准')]:
        directory.extend(['## ' + title, table(['项目', '环境和方向', '用途', '入口'], (
            [link(r['name'], r['url']), r['environment'] + ' · ' + r['domain'], cell(r['description']),
             ' · '.join(filter(None, [
                 link('使用说明', r['access']) if r.get('access') else '',
                 link(f"{len(r['papers'])} 篇相关论文", SITE + '?' + urlencode({'ref': r['name']})) if r['papers'] else '',
                 link('看榜单', SITE + '?tab=boards&board=' + r['boards'][0]) if r.get('boards') else '',
             ])) or '见项目页'] for r in resources.get(section, [])
        ))])
    atomic_write(ROOT / 'RESOURCES.md', '\n\n'.join(directory) + '\n')
    scores = ['# 具身评测排行榜', f'[切换指标与搜索方法]({SITE}?tab=boards) · [数据集与评测基准](RESOURCES.md)',
              '本站按各分榜首列指标降序排列，同分并列。任务、训练方式和硬件不同的结果不能直接横比。自报指提交方提供的结果，特殊评测条件可在网页查看。']
    for b in boards:
        scores.extend(['## ' + b['name'], b['protocol'],
                       link('官方来源', b['source']) + ' · 来源更新 ' + b['updated'] +
                       ' · 最近采集成功 ' + b['success'] + (' · **沿用上次结果**' if b['stale'] else ''),
                       table(['排名', '方法', '提交方', '条件', *b['metrics']], (
                           [str(rank), link(row['name'], row['url']), cell(row['team']),
                            cell(row['tag']) or '—', *[f'{v:.2f}' for v in row['values']]]
                           for rank, row in benchmarks.ranked(b['rows'])
                       ))])
    atomic_write(ROOT / 'LEADERBOARDS.md', '\n\n'.join(scores) + '\n')


def render(config, catalog):
    papers, news = apply_curation(config, catalog)
    industry = [row for row in papers if row['teams']]
    counts, daily = daily_report(papers, news, catalog['as_of'])
    atomic_write(ROOT / 'DAILY.md', daily)
    notice = ''
    if catalog['sources']['arXiv']['state'] != 'ok':
        notice = '> **arXiv 采集未完成**，已保留历史论文，下一轮将自动补采。'
    elif any(item['state'] != 'ok' for item in catalog['sources'].values()):
        notice = '> 部分补充来源未完成，详见本页末尾的采集状态。'
    resources, boards = research_index(ROOT, papers)
    write_resources(resources, boards)
    dataset_count = len(resources.get('datasets', []))
    benchmark_count = len(resources.get('benchmarks', []))
    score_count = sum(len(b['rows']) for b in boards)
    report = [
        f'[![具身研究雷达 · Embodied Research Radar](assets/banner.png)]({SITE})',
        '<div align="center">\n\n'
        f'**[🔎 论文检索]({SITE})　·　[🗓️ 每日新增](DAILY.md)　·　[🏢 厂商动态]({SITE}?tab=news)　·　'
        f'[🗂️ 数据集]({SITE}?tab=datasets)　·　[🧪 评测基准]({SITE}?tab=benchmarks)　·　[🏆 排行榜]({SITE}?tab=boards)**'
        '\n\n</div>',
        '追踪具身智能与机器人学习的新论文、技术报告和开源发布。按机构查工作，读中英文摘句，再回到原始数据和评测协议核对结果。',
        table(['📄 论文', '🏢 机构论文', '📢 官方动态', '🗂️ 数据集', '🧪 基准', '🏆 分榜成绩'], [
            [f"**{len(papers):,}**", str(len(industry)), str(len(news)), str(dataset_count),
             str(benchmark_count), f"{len(boards)} 榜 · {score_count} 条"]]),
        f"**{catalog['as_of']} 北京时间**　{counts}按首次收录日统计，含历史补采。",
        *([notice] if notice else []),
        f'[![论文检索与中文解读界面示例](assets/search.png)]({SITE}?q=HWM-0&team=Horizon+Robotics)',
        '## 🧭 从问题开始',
        f'- **某家公司最近做了什么？** 试试 [小米机器人]({SITE}?team=Xiaomi+Robotics)、[地平线]({SITE}?team=Horizon+Robotics) 或 [英伟达]({SITE}?team=NVIDIA)，再按方向、日期或代码线索筛选。\n'
        f'- **一篇论文提出了什么？** 打开 [HWM-0]({SITE}?q=HWM-0&team=Horizon+Robotics)，展开解读，对照方法、英文原句和署名证据。摘译含机器翻译，请回看论文核实。\n'
        f'- **复现实验从哪里开始？** 查看 [数据集与基准目录](RESOURCES.md)，比较数据类型、任务与环境，顺着项目名称查找相关论文。\n'
        f'- **哪些成绩能一起比较？** 打开 [分项排行榜]({SITE}?tab=boards)，选定评测协议再切换指标。分享地址会保留筛选条件，收藏仅保存在当前浏览器。',
        '<details>\n<summary>📱 查看手机端与评测目录截图</summary>\n\n'
        '<img src="assets/directory.png" width="72%" alt="评测基准与相关论文"> '
        '<img src="assets/mobile.png" width="24%" alt="手机端排行榜">\n\n</details>',
        '## 🏆 评测速览',
        table(['分榜', '方法数', '首位方法', '排序指标', '成绩', '来源更新'], (
            [link(b['name'], SITE + '?tab=boards&board=' + b['id']), str(len(b['rows'])),
             cell(b['rows'][0]['name']) + ('（自报）' if '自报' in b['rows'][0]['tag'] else ''),
             b['metrics'][0], format(b['rows'][0]['values'][0], '.2f'),
             link(b['updated'], b['source']) + ('（缓存）' if b['stale'] else '')] for b in boards
        )),
        f'[![网页排行榜与分项成绩示例](assets/ranking.png)]({SITE}?tab=boards)',
        '截图为界面示例，数字以最新目录为准。分榜按各自协议排序，请勿跨榜比较分数。[查看完整成绩与协议](LEADERBOARDS.md)',
        '## 📢 最近的团队动态', news_table(news[:6]),
        '仓库日期取自 GitHub 和 Hugging Face 的创建时间。正式发布日期以原始公告为准。',
        '## 📚 近期机构论文', paper_table(industry[:6]),
        '机构链接指向论文署名、OpenAlex 作者机构记录或团队项目页。',
        '## 📖 最新论文', paper_table(papers[:6]),
        f'[全部论文与动态](PAPERS.md) · [日报](DAILY.md) · [网站]({SITE}) · [原始目录](data/catalog.json)',
        '## ⚙️ 自动更新与维护',
        '北京时间每天 08:27 计划采集，15:43 检查是否需要补采。GitHub 可能延迟调度。'
        '[运行记录](https://github.com/gyongz/awesome-embodied-research/actions/workflows/update.yml) · [本地运行与收录规则](GUIDE.md) · [提交修正](https://github.com/gyongz/awesome-embodied-research/issues)',
        '## 关注团队',
        ' · '.join(map(cell, config['teams'])),
        '## 本轮采集状态',
        table(['来源', '结果', '匹配条目'], (
            [cell(name), {'ok': '成功', 'partial': '部分完成', 'error': '失败'}[status['state']]
             + (f'（{cell(status["error"])}）' if status.get('error') else ''), str(status['count'])]
            for name, status in catalog['sources'].items()
        )),
        '署名和项目回链统计本轮新增核验数。各来源匹配数在去重前统计。自动分类基于标题和摘要，关联链接由论文元数据提取。',
    ]
    archive = [
        '# 具身研究论文目录',
        f'[返回首页](README.md) · 共 {len(papers)} 篇，按论文日期倒序。标签可重叠。',
    ]
    groups = {track: [] for track in config['tracks']}
    groups['自动驾驶（相邻方向）'] = []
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


def updated_today(catalog):
    today = datetime.now(BEIJING).date().isoformat()
    return (
        catalog.get('arxiv_last_success') == today
        and not catalog.get('arxiv_pending_from')
        and not any(p.get('reading', {}).get('original') and not p['reading'].get('zh')
                    for p in catalog.get('papers', []))
        and all(item['state'] == 'ok' for item in catalog['sources'].values())
    )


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
        if (ROOT / 'data/resources.json').exists():
            config['resource_patterns'] = benchmarks.patterns(read_json(ROOT / 'data/resources.json'))
        catalog = collect(config, catalog, today - timedelta(days=args.days - 1), today, Client())
        if not catalog['papers'] and all(catalog['sources'][source]['state'] == 'error' for source in ('arXiv', 'OpenAlex')):
            parser.exit(1, '论文来源均不可用，且当前无历史论文。\n')
        if (ROOT / 'data/resources.json').exists():
            sync_boards(catalog, Client())
        atomic_write(CATALOG, json.dumps(catalog, ensure_ascii=False, indent=2) + '\n')
    elif 'as_of' not in catalog:
        parser.error('请先运行采集，生成 data/catalog.json')
    render(config, catalog)
    if not args.render_only:
        for name, status in catalog['sources'].items():
            if status['state'] != 'ok':
                level = 'error' if name == 'arXiv' else 'warning'
                print(f'::{level}::{name} 采集未完成，请查看采集状态', file=sys.stderr)
        if catalog['sources']['arXiv']['state'] != 'ok':
            parser.exit(2, 'arXiv 采集未完成，已保存本轮结果和补采起点。\n')


if __name__ == '__main__':
    main()
