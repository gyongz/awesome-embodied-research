"""Build an isolated Pages artifact from the same curated records as README."""
import json
from pathlib import Path
import shutil
import radar

ALIASES = {
    'Horizon Robotics': '地平线', 'NVIDIA': '英伟达', 'AgiBot': '智元机器人',
    'Shanghai AI Lab': '上海人工智能实验室', 'Xiaomi Robotics': '小米机器人',
    'Galbot': '银河通用', 'Unitree': '宇树科技', 'X Square Robot': '自变量',
    'Alibaba': '阿里巴巴', 'ByteDance': '字节跳动', 'ByteDance Seed': '字节跳动 Seed',
    'Tencent': '腾讯', 'Google DeepMind': '谷歌', 'Microsoft Research': '微软研究院',
    'Boston Dynamics': '波士顿动力', 'Toyota Research Institute': '丰田研究院',
}


def build(root, target):
    config = radar.read_json(root / 'sources.json')
    config['curated'] = radar.read_json(root / 'data/curated.json')
    catalog = radar.read_json(root / 'data/catalog.json')
    papers, news = radar.apply_curation(config, catalog)
    target.mkdir(parents=True, exist_ok=True)
    for asset in ('index.html', 'app.js', 'explore.js', 'style.css'):
        shutil.copyfile(root / 'web' / asset, target / asset)
    resources, boards = radar.research_index(root, papers)
    data = dict(resources=resources, boards=boards, papers=papers, news=news, aliases=ALIASES, as_of=catalog['as_of'],
                issues=[k for k, v in catalog['sources'].items() if v['state'] != 'ok'])
    (target / 'index.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
    print(f"{len(papers)} papers, {len(news)} updates → {target}")


if __name__ == '__main__':
    build(radar.ROOT, Path('_site'))
