"""Extract auditable abstract sentences and translate them locally with OPUS-MT."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess

PROPOSAL = re.compile(
    r'\b(?:we (?:first |also |therefore |here |further )?(?:propose|introduce|present|design|develop|'
    r'formulate|construct|investigate|study|explore|build|derive|release|provide)|'
    r'(?:paper|work|study|report) (?:presents|proposes|introduces|develops|investigates))\b', re.I)
METHOD = re.compile(
    r'\b(?:novel|key (?:idea|insight|innovation)|our (?:method|framework|approach|model|system)|'
    r'we (?:use|train|leverage|combine|integrate|adopt|employ)|unlike|specifically|'
    r'consists of|integrates|combines|leverages|formulates|introduces|enables|by jointly)\b', re.I)
MODEL = 'https://huggingface.co/gaudi/opus-mt-en-zh-ctranslate2/resolve/dcd22168f08b99dd34c62bc2195e31dc2f04e90b/'
FILES = {
    'config.json': 'ce02c0c0d02f285d2ff34c80b0867ccb5c4a3b250a275e6d1d2884f5499a6e46',
    'shared_vocabulary.json': '37314a6abb25ed8f8497498aeeb31fcea98de892bf00ff7c2e8c966b26fe0b82',
    'source.spm': '5775ddc9e3ff2fae91554da56468ad35ff56edaba870fea74447bc7234bfdaa8',
    'target.spm': '81dc94efa84e4025ef38d25d5d07429fe41e3eb29d44003f1db6fe98487b0052',
    'model.bin': 'f24c2bb82368f7de0196882de1d8b644d2aa54ae2439c3142f263de8a64ea2a9',
}


def extract(abstract):
    abstract = re.sub(r'(?<=[a-z]\.)(?=[A-Z][a-z])', ' ', abstract)
    sentences = [s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9(])', abstract.strip())
                 if 35 <= len(s) <= 450 and not re.search(r'https?://|www\.', s)]
    if not sentences:
        return {}
    primary = next((i for i, s in enumerate(sentences) if PROPOSAL.search(s)), 0)
    # Prefer an explicit technical contribution over a generic claim about results.
    other = [s for i, s in enumerate(sentences) if i != primary and s != sentences[primary]]
    detail = next((s for s in sentences[primary + 1:] if METHOD.search(s) or PROPOSAL.search(s)), None)
    if not detail and primary:
        detail = sentences[primary]
        primary = 0
    elif not detail and other:
        detail = next((s for s in other if METHOD.search(s)), other[0])
    return {'original': [sentences[primary]] + ([detail] if detail and detail != sentences[primary] else [])}


def verify(path, digest):
    return path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == digest


def get_model(root):
    root.mkdir(parents=True, exist_ok=True)
    for name, digest in FILES.items():
        path = root / name
        if not verify(path, digest):
            temp = path.with_suffix('.download')
            subprocess.run(['curl', '-fsSL', '--max-time', '200', '--retry', '2',
                            MODEL + name, '-o', str(temp)], check=True)
            if not verify(temp, digest):
                raise ValueError('Unexpected model digest: ' + name)
            temp.replace(path)


def clean(sentence):
    for old, new in (
        ('机器人武器', '机械臂'), ('双武器', '双臂'), ('政策', '策略'), ('代理商', '智能体'),
        ('代理人', '智能体'), ('机器人代理', '机器人智能体'), ('愿景', '视觉'),
        ('世界行动模式', '世界动作模型'), ('世界模式', '世界模型'), ('操纵', '操作'),
        ('视觉-语言-行动', '视觉语言动作'), ('视觉语言行动', '视觉语言动作'),
        ('视觉语言动作模式', '视觉语言动作模型'), ('体现的智能体', '具身智能体'),
        ('灵活操作', '灵巧操作'), ('灵活的操作', '灵巧操作'), ('灵活手', '灵巧手'),
        ('关节火力', '关节力矩'), ('联合火力', '关节力矩'),
    ):
        sentence = sentence.replace(old, new)
    sentence = re.sub(r'(?<=[一-鿿]) +(?=[一-鿿])', '', sentence)
    sentence = re.sub(r', *(?=[一-鿿])', '，', sentence)
    return sentence.strip().rstrip(',.，') + ('' if sentence.endswith(('。', '？', '?', '！')) else '。')


def translate_batch(model, tokenizer, sentences):
    encoded = [tokenizer.encode(s, out_type=str) + ['</s>'] for s in sentences]
    results = model.translate_batch(encoded, beam_size=2, max_decoding_length=180,
                                    no_repeat_ngram_size=5, max_batch_size=16)
    return [''.join(result.hypotheses[0]).replace('▁', ' ').strip() for result in results]


def enrich(catalog, root, limit, save):
    import ctranslate2
    import sentencepiece
    pending = [p for p in catalog['papers'] if p.get('reading', {}).get('original')
               and not p['reading'].get('zh')][:limit]
    if not pending:
        return
    get_model(root)
    translator = ctranslate2.Translator(str(root), device='cpu', compute_type='int8', intra_threads=4)
    tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(root / 'source.spm'))
    for i in range(0, len(pending), 32):
        rows = pending[i:i + 32]
        originals = [s for p in rows for s in p['reading']['original']]
        translated = iter(translate_batch(translator, tokenizer, originals))
        for paper in rows:
            reading = paper['reading']
            zh = [clean(next(translated)) for _ in reading['original']]
            if all(re.search(r'[一-鿿]', line) and not re.search(r'<unk>|(.{2,10})\1\1|武器', line)
                   for line in zh):
                reading['zh'] = zh
        save()
        print(f'中文解读 {i + len(rows)}/{len(pending)}', flush=True)
    missing = sum(not p.get('reading', {}).get('zh') for p in catalog['papers'])
    if missing:
        print(f'::warning::{missing} 篇论文待摘译，保留英文入口。')


if __name__ == '__main__':
    import radar
    import json
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=160)
    args = parser.parse_args()
    data = radar.read_json(radar.CATALOG)
    folder = Path(os.environ.get('RADAR_MODEL', Path.home() / '.cache/embodied-opus'))
    enrich(data, folder, args.limit, lambda: radar.atomic_write(
        radar.CATALOG, json.dumps(data, ensure_ascii=False, indent=2) + '\n'))
