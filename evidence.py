"""Check only author blocks and first-party project pages for team evidence."""
from html.parser import HTMLParser
import re
from urllib.parse import urlsplit

ARXIV_REF = re.compile(r'(?:arxiv\.org/(?:abs|pdf|html)/|arxiv:\s*)(\d{4}\.\d{4,5})(?!\d)', re.I)
PRIORITY = re.compile(r'\b(?:technical report|foundation model|generalist|vla|world.action|humanoid|dexterous)\b', re.I)


class AuthorBlock(HTMLParser):
    """LaTeXML nests the author list in a div, before the paper body."""

    def __init__(self):
        super().__init__()
        self.depth = 0
        self.parts = []
        self.skip = None

    def handle_starttag(self, tag, attrs):
        classes = dict(attrs).get('class') or ''
        if tag == 'div' and (self.depth or 'ltx_authors' in classes.split()):
            self.depth += 1
        if self.depth and tag in ('script', 'style', 'a', 'sup'):
            self.skip = tag

    def handle_endtag(self, tag):
        if tag == self.skip:
            self.skip = None
        if self.depth and tag == 'div':
            self.depth -= 1

    def handle_data(self, value):
        if self.depth and not self.skip:
            self.parts.append(value)


def author_teams(config, page, url):
    block = AuthorBlock()
    block.feed(page)
    # Text outside the author list (including acknowledgements and references)
    # cannot produce an affiliation. Avoid names found only inside email addresses.
    authors = re.sub(r'\S+@\S+|https?://\S+', ' ', ' '.join(block.parts))
    authors = ' '.join(authors.split()).casefold()
    # Author footnotes can credit grants or describe a past internship.
    authors = re.sub(
        r'\b(?:supported|sponsored|funded|financed) by\b[^.;]*|'
        r'\b(?:internship|intern|visiting student) (?:with|at)\b[^.;]*',
        ' ', authors,
    )
    found = {}
    for name, team in config['teams'].items():
        for alias in team['aliases']:
            pattern = r'(?<![\w.])' + re.escape(alias.casefold()) + r'(?!\w|\.[a-z])'
            if re.search(pattern, authors):
                found[name] = url
                break
    if 'ByteDance Seed' in found:
        found.pop('ByteDance', None)
    return found


def official_project(config, url):
    try:
        parts = urlsplit(url)
    except ValueError:
        return None
    # Authority must be an exact configured host or organization. Never fetch
    # arbitrary URLs from metadata, including redirect targets.
    if parts.scheme != 'https' or not parts.path.strip('/') or parts.query:
        return None
    host = parts.netloc.lower()
    team = config.get('project_hosts', {}).get(host)
    if team:
        return team, parts._replace(fragment='').geturl()
    if host == 'github.com':
        match = re.fullmatch(r'/([\w-]+)/([\w.-]+)/?', parts.path)
        if match and match[2] not in ('.', '..'):
            for source in config['news']:
                if source['adapter'] == 'github' and source['account'].lower() == match[1].lower():
                    return source['team'], f'https://raw.githubusercontent.com/{match[1]}/{match[2]}/HEAD/README.md'
    return None


def check_projects(config, papers, fetch, limit=20):
    checked = hits = errors = 0
    for row in papers:
        if not row['id'].startswith('arxiv:'):
            continue
        override = config['curated']['papers'].get(row['id'][6:], {})
        links = {**row['links'], **override.get('links', {})}
        for url in dict.fromkeys(links.values()):
            project = official_project(config, url)
            if not project or project[0] in override.get('teams', {}) or project[0] in row['teams']:
                continue
            if checked >= limit:
                return checked, hits, errors
            team, endpoint = project
            checked += 1
            try:
                page = fetch(endpoint).decode('utf-8', 'replace')
            except (OSError, ValueError):
                errors += 1
                continue
            # Require a backlink to this exact paper from the project, not a
            # company domain alone. Multi-paper lists need manual confirmation.
            if set(ARXIV_REF.findall(page)) == {row['id'][6:]}:
                row['teams'][team] = url
                hits += 1
    return checked, hits, errors


def check_authors(config, papers, fetch, limit=16):
    candidates = [
        row for row in papers
        if row['id'].startswith('arxiv:') and row['version'] > 0
        and not row['teams'] and row['id'][6:] not in config['curated']['papers']
        and row.get('author_check_version') != row['version']
    ]
    # Reserve a quarter of each run for the oldest unchecked papers.
    priority = sorted(candidates, key=lambda row: not PRIORITY.search(row['title']))
    backlog = list(reversed(candidates))[:limit // 4]
    queue = {row['id']: row for row in backlog + priority}
    checked = hits = errors = 0
    for row in list(queue.values())[:limit]:
        url = f'https://arxiv.org/html/{row["id"][6:]}v{row["version"]}'
        checked += 1
        try:
            page = fetch(url).decode('utf-8', 'replace')
        except (ValueError, OSError) as error:
            if str(error) == 'HTTP 404':
                row['author_check_version'] = row['version']
                continue
            errors += 1
            if errors >= 3:
                break
            continue
        teams = author_teams(config, page, url)
        row['teams'].update(teams)
        row['author_check_version'] = row['version']
        hits += bool(teams)
    return checked, hits, errors
