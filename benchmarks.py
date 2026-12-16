"""Read public leaderboard snapshots, keeping protocols and units separate."""
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from html.parser import HTMLParser
import json
import re
from urllib.parse import urlsplit

TWIN = 'https://robotwin-platform.github.io/data/robotwin_leaderboard.json'
DOJO = 'https://robodojo-benchmark.com/data/leaderboard.generated.json'
CASA = 'https://robocasa.ai/leaderboard.html'
FEEDS = {'RoboTwin': TWIN, 'RoboCasa': CASA, 'RoboDojo': DOJO}


def number(value):
    if isinstance(value, bool) or not isinstance(value, (float, int)) or not 0 <= value <= 100:
        raise ValueError('缺失或越界的分数')
    return value


def entry(name, team, scores, tag='', note='', url=''):
    if not all(isinstance(s, str) and s.strip() for s in (name, team)):
        raise ValueError('缺少方法或团队')
    if url and (not isinstance(url, str) or urlsplit(url).scheme != 'https' or not urlsplit(url).hostname):
        raise ValueError('来源地址异常')
    return dict(name=name.strip(), team=team.strip(), values=[number(v) for v in scores],
                tag=tag, note=note, url=url)


def ranked(rows, column=0):
    last = None
    for position, row in enumerate(sorted(rows, key=lambda r: -r['values'][column]), 1):
        value = row['values'][column]
        if value != last:
            rank = position
        last = value
        yield rank, row


def board(key, name, source, updated, protocol, metrics, rows):
    if not rows or len({(r['name'], r['team']) for r in rows}) != len(rows):
        raise ValueError('榜单为空或出现重复方法')
    if any(len(row['values']) != len(metrics) for row in rows):
        raise ValueError('分数维度不一致')
    return dict(id=key, name=name, source=source, updated=date.fromisoformat(updated).isoformat(),
                protocol=protocol, metrics=metrics, rows=[row for _, row in ranked(rows)])


def twin(blob):
    data = json.loads(blob)
    info = data['board']
    if info['id'] != 'robotwin2' or not re.search(r'\b50 tasks\b', info['train_data']) or not re.search(r'\b100 trials/task\b', info['eval_protocol']):
        raise ValueError('RoboTwin 评测协议已改变')
    splits = {'cotrain': [], 'sft': []}
    for item in data['entries']:
        if item.get('ranking_eligible') is False:
            continue
        easy, hard = number(item['easy_mean']), number(item['hard_mean'])
        avg = float(((Decimal(str(easy)) + Decimal(str(hard))) / 2).quantize(Decimal('.01'), rounding=ROUND_HALF_UP))
        tags = {True: '使用深度', False: '无深度', None: '深度未知'}[item.get('depth')]
        if item.get('result_status') == 'submitter-reported':
            tags += ' · 自报'
        note = ' '.join(filter(None, [item.get('evaluation_note'), item.get('training_note')]))
        splits[item['setting']].append(entry(item['name'], item['contributor'], [avg, easy, hard],
                                             tags, note, item.get('source_url', '')))
    return [board(key, 'RoboTwin 2.0 · ' + label, 'https://robotwin-platform.github.io/leaderboard.html',
                  info['updated'], '50 项双臂任务，每项在标准和随机化环境各测 100 次。均值取两组成功率的算术平均。' + protocol,
                  ['平均成功率 %', '标准环境 %', '随机环境 %'], splits[setting])
            for key, setting, label, protocol in [
                ('twin', 'cotrain', '联合训练', '一个策略覆盖全部任务。'),
                ('single', 'sft', '单任务微调', '每个任务单独微调。')]]


def dojo(blob):
    data = json.loads(blob)
    updated = data['updatedAt']['iso'][:10]
    sim, real = [], []
    for item in data['sim']:
        dims = item['dimensions']
        # Agent submissions lack the Open dimension. Their average is not comparable.
        if 'open' not in dims:
            continue
        sim.append(entry(item['model'], item['team'], [item['score'], item['successRate']] + [
            dims[d]['score'] for d in ('generalization', 'precision', 'longHorizon', 'memory', 'open')]))
    for item in data['realworld']:
        real.append(entry(item['model'], item['team'], [item['score'], item['successRate']] + [
            item['dimensions'][d]['score'] for d in ('arxX5', 'piper', 'piperX')]))
    url = 'https://robodojo-benchmark.com/leaderboard'
    return [
        board('sim', 'RoboDojo · 仿真', url + '?bench=sim', updated,
              '仅统计包含 Open 的完整仿真评测。分项展示 Score，成功率单独列出。不混入缺少开放任务的 Agent 赛道。',
              ['综合分', '成功率 %', '泛化', '精度', '长程', '记忆', '开放任务'], sim),
        board('real', 'RoboDojo · 真机', url, updated,
              '在三种机械臂上开展实机评测。各机型展示 Score，成功率单独列出。',
              ['综合分', '成功率 %', 'ARX X5', 'Piper', 'Piper X'], real),
    ]


class CasaTable(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.row = None
        self.field = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'tr' and 'data-overall' in a:
            self.row = dict(scores=[float(a['data-' + k]) for k in ('overall','atomic','comp-seen','comp-unseen')],
                            name='', team='', tag='', url='')
        if self.row is None:
            return
        for cls, field in [('rc-lb-policy-name', 'name'), ('rc-lb-submitter-cell', 'team'), ('rc-lb-type-badge', 'tag')]:
            if cls in (a.get('class') or '').split():
                self.field = field
                if field == 'name':
                    self.row['url'] = a.get('href', '')

    def handle_data(self, data):
        if self.field:
            self.row[self.field] += data.strip()

    def handle_endtag(self, tag):
        if tag in ('a','span','td','tr'):
            self.field = None
        if self.row is not None and tag == 'tr':
            self.rows.append(entry(**self.row))
            self.row = None


def casa(blob):
    html = blob.decode('utf-8')
    parser = CasaTable()
    parser.feed(html)
    expected = re.search(r'(\d+)</strong>\s*<span[^>]*>Models Evaluated', html)
    stamp = re.search(r'rc-lb-updated">Updated ([\d/]+)', html)
    tasks = re.search(r'(\d+)</strong>\s*<span[^>]*>Tasks', html)
    if not tasks or tasks[1] != '50' or not stamp or not expected or int(expected[1]) != len(parser.rows):
        raise ValueError('RoboCasa 页面结构或条数异常')
    return [board('casa', 'RoboCasa365 · 多任务', CASA, datetime.strptime(stamp[1], '%m/%d/%Y').date().isoformat(),
                  '多任务学习榜共 50 项任务。综合分沿用官方 Overall，分项为原子任务、已见组合和未见组合的成功率。',
                  ['综合分', '原子任务 %', '已见组合 %', '未见组合 %'], parser.rows)]


PARSERS = {'RoboTwin': twin, 'RoboCasa': casa, 'RoboDojo': dojo}


def refresh(previous, fetch, day):
    result = {}
    for name, endpoint in FEEDS.items():
        old = previous.get(name, {})
        try:
            boards = PARSERS[name](fetch(endpoint))
            older = {b['id']: b for b in old.get('boards', [])}
            if any(b['updated'] < older.get(b['id'], {}).get('updated', '') for b in boards):
                raise ValueError('来源返回了旧版榜单')
            if any(len(b['rows']) < len(older.get(b['id'], {}).get('rows', [])) * .8 for b in boards):
                raise ValueError('参评方法数异常下降')
            result[name] = dict(checked=day, success=day, state='ok', boards=boards)
        except (OSError, ValueError, TypeError, KeyError, AttributeError, IndexError, ArithmeticError) as error:
            result[name] = {**old, 'boards': old.get('boards', []), 'checked': day,
                            'state': 'error', 'error': str(error)[:140]}
    return result


def flatten(snapshot):
    return [{**b, 'success': source['success'], 'stale': source['state'] != 'ok'}
            for source in snapshot.values() for b in source['boards']]


def patterns(resources):
    result = {}
    for group in resources.values():
        for item in group:
            names = [item['name'], *item.get('aliases', [])]
            aliases = [re.escape(n) if n == 'SIMPLER' else '(?i:' + re.escape(n) + ')' for n in names]
            result[item['name']] = re.compile(r'(?<![a-zA-Z0-9])(?:' + '|'.join(aliases) + r')(?![a-zA-Z0-9])')
    return result


def mentions(patterns, title, summary):
    text = title + ' ' + summary
    found = [name for name, regex in patterns.items() if regex.search(text)]
    return {'mentions': found} if found else {}


def related(resources, papers):
    # A mention indicates a reading lead only, never an evaluated result.
    rules = patterns(resources)
    for group in resources.values():
        for item in group:
            name = item['name']
            item['papers'] = [p['id'] for p in papers if name in p.get('mentions', []) or
                              rules[name].search(' '.join([p['title'], *p.get('reading', {}).get('original', [])]))]
    return resources
