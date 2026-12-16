"""Export current manually authored drafts for the opt-in Pixel Direct preview.

This never approves designs, changes the review catalog, or includes rejected bulk assets.
Run from any directory after staging new drafts; commit the resulting preview assets.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / 'pixel-rebuild-catalog.json'
STAGING = ROOT / 'pixel-direct-staging'
PREVIEW = ROOT / 'pixel-direct-preview'
APPROVED = ROOT / 'pixel-direct-approved'


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def main():
    catalog = read(CATALOG)
    approved = read(APPROVED / 'manifest.json')
    words = {entry['word'].strip().lower() for entry in approved}
    files = {entry['file'] for entry in approved}
    hashes = {entry['sha256'] for entry in approved}
    pending = []
    batches = {}
    for entry in catalog:
        if entry['status'] != 'rendered':
            continue
        word, filename, digest, batch = (entry[key] for key in ('word', 'file', 'sha256', 'batch'))
        key = word.strip().lower()
        if not key or key in words or filename in files or digest in hashes:
            raise ValueError(f'Duplicate preview entry: {word}')
        if not re.fullmatch(r'[a-z0-9_]+\.gif', filename) or not re.fullmatch(r'[a-f0-9]{64}', digest) or not re.fullmatch(r'[a-zA-Z0-9_-]+', batch):
            raise ValueError(f'Invalid preview metadata: {word}')
        if batch not in batches:
            batches[batch] = {item['word']: item for item in read(STAGING / batch / 'manifest.json')}
        record = batches[batch].get(word)
        if not record or record.get('status') != 'rendered' or record.get('file') != filename or record.get('sha256') != digest:
            raise ValueError(f'Staging manifest mismatch: {word}')
        data = (STAGING / batch / filename).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f'Staged asset checksum mismatch: {word}')
        pending.append(({'word': word, 'file': filename, 'status': 'rendered', 'sha256': digest}, data))
        words.add(key)
        files.add(filename)
        hashes.add(digest)
    PREVIEW.mkdir(exist_ok=True)
    for entry, data in pending:
        (PREVIEW / entry['file']).write_bytes(data)
    (PREVIEW / 'manifest.json').write_text(json.dumps([entry for entry, _ in pending], ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Exported {len(pending)} technically validated, visually unreviewed preview GIFs; {len(approved)} approved GIFs remain separate.')
    print('No approvals or review records changed.')


if __name__ == '__main__':
    main()
