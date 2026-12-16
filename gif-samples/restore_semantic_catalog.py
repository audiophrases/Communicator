"""Restore the quality-first catalog after the rejected bulk conversion.
Preserve all original approved assets, manual staged designs and review history.
Move bulk-conversion output out of production without deleting the files.
"""
from collections import Counter
from pathlib import Path
import shutil
import pixel_rebuild as r


def main():
    catalog = r.read(r.CATALOG)
    approved = r.read(r.APPROVED / 'manifest.json')
    r.validate(approved, r.APPROVED)
    archive = r.STAGING / 'rejected-bulk-conversion'
    archive.mkdir(exist_ok=True)
    if not (archive / 'catalog-before-restoration.json').exists():
        r.write(archive / 'catalog-before-restoration.json', catalog)
    source = r.ROOT / 'pixel-direct-automated'
    if source.exists():
        target = archive / 'previous-production-assets'
        if target.exists(): raise ValueError('Archive already exists; refusing to overwrite')
        shutil.move(str(source), str(target))
    lookup = {r.key(e['word']): e for e in approved}
    latest = {}
    for folder in sorted(r.STAGING.glob('p*')):
        manifest = folder / 'manifest.json'
        if not manifest.is_file(): continue
        reviews = {r.key(x['word']): x for x in r.read(folder / 'review.json')} if (folder / 'review.json').is_file() else {}
        for entry in r.read(manifest):
            k = r.key(entry['word'])
            if k in lookup: continue
            if k in latest and latest[k]['revision'] >= entry['revision']: continue
            actual = r.inspect(folder / entry['file'])
            if actual['sha256'] != entry['sha256']: raise ValueError(f'Changed manual draft: {k}')
            entry = dict(entry, status='rendered')
            review = reviews.get(k)
            if review and review['sha256'] == entry['sha256'] and review['decision'] == 'revise':
                entry.update(status='needs_revision', review=review)
            latest[k] = entry
    restored = []
    for old in catalog:
        k = r.key(old['word'])
        if k in lookup: entry = lookup[k]
        elif k in latest: entry = latest[k]
        else: entry = {**{field:old[field] for field in ('word','ca','kind','pages','file','legacy_source')},'status':'planned','revision':0}
        restored.append(entry)
    r.write(r.CATALOG, restored)
    print('Restored semantic catalog:',dict(Counter(e['status'] for e in restored)))
    print('Bulk conversions archived and excluded from production. No files deleted.')
    print('Manual drafts pending visual review:',[e['word'] for e in restored if e['status']=='rendered'])

if __name__ == '__main__': main()
