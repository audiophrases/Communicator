"""Technical audit of current manual drafts and approved assets, without visual approval."""
from collections import Counter
from pixel_rebuild import read, inspect, key, filename, CATALOG, STAGING, APPROVED, validate


def main():
    catalog = read(CATALOG)
    approved = read(APPROVED / 'manifest.json')
    validate(approved, APPROVED)
    seen_words = {key(e['word']) for e in approved}
    seen_files = {e['file'] for e in approved}
    hashes = {e['sha256']: e['word'] for e in approved}
    pixels = {e['pixel_sha256']: e['word'] for e in approved}
    manifests = {}
    count = 0
    for e in catalog:
        if e['status'] != 'rendered':
            continue
        folder = STAGING / e['batch']
        if e['batch'] not in manifests:
            manifests[e['batch']] = {key(r['word']): r for r in read(folder / 'manifest.json')}
        word = key(e['word'])
        m = manifests[e['batch']][word]
        if m['status'] != 'rendered' or m['revision'] != e['revision'] or m['file'] != filename(e['word']):
            raise ValueError(f'Incorrect draft metadata: {word}')
        actual = inspect(folder / m['file'])
        for field in ('sha256', 'pixel_sha256', 'width', 'height', 'frames', 'unique_frames'):
            if actual[field] != m[field]:
                raise ValueError(f'Draft mismatch {field}: {word}')
        if e['sha256'] != m['sha256'] or actual['unique_frames'] < 2 or (actual['width'], actual['height']) != (240,240):
            raise ValueError(f'Invalid animated draft: {word}')
        if word in seen_words or m['file'] in seen_files:
            raise ValueError(f'Duplicate draft identity: {word}')
        for field, existing in [('sha256', hashes), ('pixel_sha256', pixels)]:
            value = actual[field]
            if value in existing:
                raise ValueError(f'Duplicate animation: {word} and {existing[value]}')
            existing[value] = word
        seen_words.add(word)
        seen_files.add(m['file'])
        count += 1
    print(f'Technically validated {len(approved)} approved assets and {count} current manual drafts.')
    print('No duplicate filenames, binary hashes or decoded animation hashes.')
    print('Catalog:', dict(Counter(e['status'] for e in catalog)))
    print('Visual verification remains pending; no status changes or publication performed.')

if __name__ == '__main__':
    main()
