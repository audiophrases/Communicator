"""Small-batch Pixel Direct workflow; staging and approval are separate operations."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import shutil
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw
import generate_pixel_direct as engine
from pixel_scenes import SCENES

ROOT = Path(__file__).resolve().parent
LEGACY = ROOT / 'pixel-direct-set'
APPROVED = ROOT / 'pixel-direct-approved'
STAGING = ROOT / 'pixel-direct-staging'
CATALOG = ROOT / 'pixel-rebuild-catalog.json'
COLOURS = ['#fff1a8', '#bfe8c1', '#bcdcfb', '#ffd3a3', '#ececec', '#dccbf5', '#fbcfe0', '#f9b9b2']
CRITERIA = {'semantic': 40, 'recognisable': 20, 'distinct': 15, 'motion': 10, 'legibility': 10, 'style': 5}

def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))

def write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix('.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    tmp.replace(p)

def key(word):
    return word.strip().lower()

def filename(word):
    # Stable, collision-proof identity for punctuation and different spellings.
    name = key(word)
    stem = re.sub(r'[^a-z0-9]+', '_', name).strip('_') or 'symbol'
    return stem[:60] + '_' + hashlib.sha256(name.encode()).hexdigest()[:16] + '.gif'

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def inspect(p):
    pixels = hashlib.sha256()
    unique = set()
    with Image.open(p) as im:
        if im.format != 'GIF' or im.size != (240, 240):
            raise ValueError(f'Invalid GIF format or dimensions: {p.name}')
        n = im.n_frames
        for i in range(n):
            im.seek(i)
            frame = im.convert('RGBA')
            if not frame.getchannel('A').getbbox():
                raise ValueError(f'Blank frame {i}: {p.name}')
            # Ignore meaningless RGB values in transparent pixels.
            clean = Image.new('RGBA', frame.size)
            clean.alpha_composite(frame)
            data = clean.tobytes()
            pixels.update(data)
            unique.add(hashlib.sha256(data).digest())
    return {'sha256': digest(p), 'pixel_sha256': pixels.hexdigest(), 'width': 240, 'height': 240, 'frames': n, 'unique_frames': len(unique), 'bytes': p.stat().st_size}

def init():
    APPROVED.mkdir(exist_ok=True)
    manifest = APPROVED / 'manifest.json'
    if not manifest.exists():
        write(manifest, [])
    if CATALOG.exists():
        print('Existing catalog preserved.')
        return
    entries = []
    seen = set()
    for old in read(LEGACY / 'manifest.json'):
        word = key(old['word'])
        if word in seen:
            raise ValueError(f'Duplicate vocabulary identity: {word}')
        seen.add(word)
        entries.append({'word': old['word'], 'ca': old.get('ca', ''), 'kind': old['kind'], 'pages': old['pages'], 'file': filename(word), 'status': 'planned', 'revision': 0, 'legacy_source': old['source']})
    if len({e['file'] for e in entries}) != len(entries):
        raise ValueError('Filename collision')
    write(CATALOG, entries)
    print(f'Initialized {len(entries)} planned entries. Legacy files untouched.')

def gallery(folder, entries):
    cards = []
    for e in entries:
        word = html.escape(e['word'])
        concept = html.escape(e['concept'])
        file = html.escape(e['file'], quote=True)
        cards.append(f'<article><h2>{word}</h2><p>{concept}</p><div class="samples">' + ''.join(f'<div style="background:{c}"><img src="{file}" alt="{word}"></div>' for c in COLOURS) + '</div></article>')
    (folder / 'index.html').write_text('<!doctype html><meta charset="utf-8"><title>Pixel Direct review</title><style>body{font:16px system-ui;max-width:1100px;margin:24px auto}article{border:1px solid #ccc;padding:12px;margin:12px 0}.samples{display:flex;flex-wrap:wrap;gap:6px}.samples div{border-radius:8px;padding:4px}.samples img{width:80px;height:80px;image-rendering:pixelated}</style><h1>Staged GIFs — visual review required</h1>' + ''.join(cards), encoding='utf-8')
    for start in range(0, len(entries), 5):
        subset = entries[start:start+5]
        sheet = Image.new('RGB', (1100, 170 * len(subset)), '#f5f5f5')
        draw = ImageDraw.Draw(sheet)
        for row, e in enumerate(subset):
            y = row * 170
            draw.text((8, y+5), e['word'] + ' — ' + e['concept'], fill='black')
            with Image.open(folder / e['file']) as im:
                for j, k in enumerate([0, im.n_frames//4, im.n_frames//2, 3*im.n_frames//4, im.n_frames-1]):
                    im.seek(k)
                    sprite = im.convert('RGBA').resize((128,128), Image.Resampling.NEAREST)
                    x = 10 + j*148
                    draw.rectangle((x,y+25,x+127,y+152),fill=COLOURS[j])
                    sheet.paste(sprite,(x,y+25),sprite)
                    draw.text((x,y+154),str(k+1),fill='black')
                for j,c in enumerate(COLOURS):
                    im.seek(im.n_frames//2)
                    sprite = im.convert('RGBA').resize((64,64),Image.Resampling.NEAREST)
                    x=770+(j%4)*78; yy=y+22+(j//4)*73
                    draw.rectangle((x,yy,x+63,yy+63),fill=c)
                    sheet.paste(sprite,(x,yy),sprite)
        sheet.save(folder / f'contact-{start//5+1}.png')
    # Automatically produce complete decoded-frame strips for every new batch.
    for start in range(0, len(entries), 2):
        subset = entries[start:start+2]
        sheet = Image.new('RGB', (1260, 340 * len(subset)), '#f5f5f5')
        draw = ImageDraw.Draw(sheet)
        for row, e in enumerate(subset):
            y = row * 340
            draw.text((8, y+5), e['word'] + ' — all decoded frames in order', fill='black')
            with Image.open(folder / e['file']) as im:
                for i in range(im.n_frames):
                    im.seek(i)
                    x = 8 + (i % 14) * 89
                    yy = y + 25 + (i // 14) * 101
                    sprite = im.convert('RGBA').resize((80,80), Image.Resampling.NEAREST)
                    draw.rectangle((x,yy,x+79,yy+79), fill=COLOURS[1])
                    sheet.paste(sprite, (x,yy), sprite)
                    draw.text((x,yy+81), f'{i+1}: {im.info.get("duration", 0)}ms', fill='black')
        sheet.save(folder / f'frames-{start//2+1}.png')

def stage(batch, words, legacy=False):
    if not re.fullmatch(r'[a-z0-9_-]+', batch):
        raise ValueError('Invalid batch ID')
    if not 1 <= len(words) <= 15 or len(set(map(key,words))) != len(words):
        raise ValueError('Select 1–15 distinct words per batch')
    catalog = read(CATALOG)
    lookup = {key(e['word']): e for e in catalog}
    for word in words:
        if key(word) not in lookup or key(word) not in SCENES:
            raise ValueError(f'No registered word-specific scene for {word!r}')
    folder = STAGING / batch
    if folder.exists():
        raise ValueError('Batch already exists; choose a new revision ID')
    folder.mkdir(parents=True)
    old = {key(e['word']): e for e in read(LEGACY / 'manifest.json') if e['source'] == 'prototype'}
    entries = []
    with tempfile.TemporaryDirectory() as tmp:
        for word in words:
            k = key(word)
            e = dict(lookup[k])
            fn, concept = SCENES[k]
            output = folder / e['file']
            if legacy:
                if k not in old:
                    raise ValueError('Legacy review is restricted to original prototypes')
                shutil.copyfile(LEGACY / old[k]['file'], output)
            else:
                engine.OUT_DIR = folder
                engine.build_gif(e['file'], fn, Path(tmp))
            e.update(inspect(output), concept=concept, batch=batch, status='rendered', revision=e['revision']+1)
            entries.append(e)
            print(f'Staged {word}: {e["unique_frames"]} distinct frames')
    write(folder / 'manifest.json', entries)
    write(folder / 'review.json', [{'word': e['word'], 'sha256': e['sha256'], 'decision': 'pending', 'reviewer': '', 'notes': '', 'scores': {c: 0 for c in CRITERIA}} for e in entries])
    gallery(folder, entries)
    # Persist revision and staging progress; never downgrade an approved entry.
    for e in entries:
        item = lookup[key(e['word'])]
        if item['status'] != 'approved':
            item.update({k: e[k] for k in ('concept', 'batch', 'revision', 'status', 'sha256')})
    write(CATALOG, catalog)
    print(f'Review the animations in {folder / "index.html"} and contact sheets. Nothing published.')

def validate(entries, folder):
    words, files, hashes, decoded = set(), set(), set(), set()
    for e in entries:
        if e['status'] != 'approved' or e['file'] != filename(e['word']):
            raise ValueError(f'Invalid approval or filename: {e["word"]}')
        actual = inspect(folder / e['file'])
        if actual['sha256'] != e['sha256'] or actual['pixel_sha256'] != e['pixel_sha256']:
            raise ValueError(f'Asset changed after review: {e["word"]}')
        for value, seen in [(key(e['word']), words), (e['file'], files), (actual['sha256'], hashes), (actual['pixel_sha256'], decoded)]:
            if value in seen:
                raise ValueError(f'Duplicate published asset: {e["word"]}')
            seen.add(value)

def publish(batch):
    if not re.fullmatch(r'[a-z0-9_-]+', batch):
        raise ValueError('Invalid batch ID')
    folder = STAGING / batch
    entries = read(folder / 'manifest.json')
    reviews = {key(r['word']): r for r in read(folder / 'review.json')}
    manifest = APPROVED / 'manifest.json'
    current = read(manifest)
    validate(current, APPROVED)
    catalog = read(CATALOG)
    lookup = {key(e['word']): e for e in catalog}
    candidates = []
    for e in entries:
        r = reviews[key(e['word'])]
        if r['decision'] != 'approved':
            if r['decision'] == 'revise' and r['sha256'] == e['sha256'] and digest(folder / e['file']) == e['sha256'] and r['reviewer'].strip() and r['notes'].strip():
                item = lookup[key(e['word'])]
                if item['status'] != 'approved':
                    item.update(dict(e, status='needs_revision', review=r))
            continue
        s = r['scores']
        if not r['reviewer'].strip() or not r['notes'].strip() or r['sha256'] != e['sha256'] or digest(folder / e['file']) != e['sha256']:
            raise ValueError(f'Missing or stale review: {e["word"]}')
        if set(s) != set(CRITERIA) or any(type(s[c]) is not int or not 0 <= s[c] <= m for c,m in CRITERIA.items()) or sum(s.values()) < 90 or s['semantic'] < 36 or s['recognisable'] < 18:
            raise ValueError(f'Quality gate failed: {e["word"]}')
        if any(key(x['word']) == key(e['word']) for x in current):
            raise ValueError(f'Already approved: {e["word"]}; replacements require a separate reviewed migration')
        candidates.append(dict(e, status='approved', review=r, quality_score=sum(s.values())))
    if not candidates:
        write(CATALOG, catalog)
        print('No approved candidates; revision decisions recorded, nothing published.')
        return
    with tempfile.TemporaryDirectory() as tmp:
        combined = Path(tmp)
        for e in current:
            shutil.copyfile(APPROVED / e['file'], combined / e['file'])
        for e in candidates:
            shutil.copyfile(folder / e['file'], combined / e['file'])
        validate(current+candidates, combined)
    for e in candidates:
        shutil.copyfile(folder / e['file'], APPROVED / e['file'])
        lookup[key(e['word'])].update(e)
    write(CATALOG, catalog)
    write(manifest, current+candidates)
    print(f'Published {len(candidates)} reviewed GIFs; total approved: {len(current)+len(candidates)}')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('init')
    p = sub.add_parser('stage'); p.add_argument('batch'); p.add_argument('words', nargs='+'); p.add_argument('--legacy', action='store_true')
    p = sub.add_parser('publish'); p.add_argument('batch')
    sub.add_parser('validate')
    args = parser.parse_args()
    if args.command == 'init': init()
    elif args.command == 'stage': stage(args.batch, args.words, args.legacy)
    elif args.command == 'publish': publish(args.batch)
    else:
        entries = read(APPROVED / 'manifest.json')
        validate(entries, APPROVED)
        print(f'Validated {len(entries)} approved GIFs')

if __name__ == '__main__':
    main()
