"""Import public chunks without downloading or exposing Mongo credentials.

Prepare creates a local one-time bearer capability and a hash-only Atlas permit.
The operator inserts that permit via the Atlas connector, uploads the pinned
public chunks, then removes the permit and destroys the local capability.
"""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import argparse
import json
import os
from pathlib import Path
import secrets
import ssl
import time
from urllib.error import HTTPError, URLError
from urllib.request import HTTPSHandler, HTTPRedirectHandler, Request, build_opener
from uuid import uuid4

from scripts.build_data_manifest import CACHE, MANIFEST

# This repository is the isolated sandbox copy. Keep its import target pinned
# here so this script cannot post to the shared/original deployment.
BASE = 'https://nosleepclub-nasa-spherex-sandbox.vercel.app'
TOKEN_PATH = CACHE / 'import-capability.token'
PERMIT_PATH = CACHE / 'import-permit.json'


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, new_url):
        return None


def post_chunk(opener, digest, payload, token):
    request = Request(BASE + '/api/data_import', data=payload, method='POST', headers={
        'Authorization': 'Bearer ' + token,
        'X-Data-Chunk-SHA256': digest,
        'Content-Type': 'application/octet-stream',
    })
    try:
        response = opener.open(request, timeout=60)
    except HTTPError as response:
        pass
    with response:
        status = response.status
        headers = response.headers
        body = response.read(4096)
    try:
        value = json.loads(body)
    except json.JSONDecodeError:
        value = None
    return status, headers, value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--upload', action='store_true')
    args = parser.parse_args()
    if args.prepare == args.upload:
        parser.error('Choose --prepare or --upload')
    if args.prepare:
        token = secrets.token_urlsafe(32)
        if TOKEN_PATH.exists() or PERMIT_PATH.exists():
            raise SystemExit('Existing migration capability; inspect/revoke before preparing another')
        CACHE.mkdir(parents=True, exist_ok=True)
        TOKEN_PATH.write_text(token, encoding='ascii')
        issued = datetime.now(timezone.utc)
        permit = {'_id': sha256(MANIFEST.read_bytes()).hexdigest(), 'issued_at': issued.isoformat(),
                  'token_sha256': sha256(token.encode('ascii')).hexdigest(),
                  'expires_at': (issued + timedelta(minutes=45)).isoformat()}
        PERMIT_PATH.write_text(json.dumps(permit) + '\n', encoding='ascii')
        print('Prepared local capability and hash-only permit. No Mongo URI read or exported.')
        return
    token = os.environ.get('SPHEREX_PUBLIC_DATA_IMPORT') or TOKEN_PATH.read_text(encoding='ascii')
    value = json.loads(MANIFEST.read_bytes())
    chunks = {c['sha256']: c['bytes'] for entry in value['assets'].values() for c in entry['chunks']}
    report = {'schema_version': 1, 'base_url': BASE, 'manifest_sha256': sha256(MANIFEST.read_bytes()).hexdigest(),
              'started_at': datetime.now(timezone.utc).isoformat(), 'requests': [], 'completed': False}
    receipt = CACHE / ('import-receipt-' + uuid4().hex + '.json')
    opener = build_opener(NoRedirect(), HTTPSHandler(context=ssl.create_default_context()))
    try:
        for i, (digest, size) in enumerate(sorted(chunks.items())):
            payload = (CACHE / digest).read_bytes()
            if len(payload) != size or sha256(payload).hexdigest() != digest:
                raise RuntimeError('Local public chunk integrity failure')
            for attempt in range(2):
                started = time.monotonic()
                try:
                    status, headers, body = post_chunk(opener, digest, payload, token)
                except (OSError, URLError, TimeoutError) as error:
                    report['requests'].append({'index': i, 'sha256': digest, 'bytes': size, 'attempt': attempt + 1,
                        'status': None, 'transport_error': type(error).__name__,
                        'elapsed_seconds': round(time.monotonic() - started, 3)})
                    if attempt == 1:
                        raise RuntimeError('Import transport failed; see retained receipt') from None
                    continue
                report['requests'].append({'index': i, 'sha256': digest, 'bytes': size, 'attempt': attempt + 1,
                    'status': status, 'elapsed_seconds': round(time.monotonic() - started, 3),
                    'request_id': headers.get('X-Vercel-Id')})
                if status == 200:
                    if body != {'uploaded': True, 'bytes': size, 'sha256': digest}:
                        raise RuntimeError('Import acknowledgement does not match pinned chunk')
                    break
                if status not in (502, 503, 504) or attempt == 1:
                    raise RuntimeError('Import rejected: HTTP ' + str(status))
            if (i + 1) % 25 == 0:
                print(f'Imported {i + 1}/{len(chunks)} pinned chunks', flush=True)
        report['completed'] = True
        report['chunk_count'] = len(chunks)
        report['stored_bytes'] = sum(chunks.values())
    finally:
        report['finished_at'] = datetime.now(timezone.utc).isoformat()
        with receipt.open('x', encoding='ascii') as stream:
            stream.write(json.dumps(report, indent=2) + '\n')
        print('Receipt: ' + str(receipt), flush=True)
    print('Import completed. Revoke Atlas permit before release acceptance.', flush=True)


if __name__ == '__main__':
    main()
