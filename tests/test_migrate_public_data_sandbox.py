import json
import unittest
from urllib.parse import urlsplit

from scripts import migrate_public_data


class Response:
    status = 200
    headers = {'X-Vercel-Id': 'test-request'}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size):
        return json.dumps({'uploaded': True, 'bytes': 4, 'sha256': 'abcd'}).encode()


class Opener:
    def __init__(self):
        self.request = None
        self.timeout = None

    def open(self, request, timeout):
        self.request = request
        self.timeout = timeout
        return Response()


class SandboxMigrationTests(unittest.TestCase):
    def test_target_is_pinned_to_the_isolated_sandbox(self):
        target = urlsplit(migrate_public_data.BASE)
        self.assertEqual(target.scheme, 'https')
        self.assertEqual(target.netloc, 'nosleepclub-nasa-spherex-sandbox.vercel.app')

    def test_chunk_upload_uses_only_the_pinned_sandbox_endpoint(self):
        opener = Opener()
        status, headers, body = migrate_public_data.post_chunk(opener, 'abcd', b'data', 'capability')
        self.assertEqual(status, 200)
        self.assertEqual(headers['X-Vercel-Id'], 'test-request')
        self.assertEqual(body, {'uploaded': True, 'bytes': 4, 'sha256': 'abcd'})
        self.assertEqual(opener.request.full_url, migrate_public_data.BASE + '/api/data_import')
        self.assertEqual(opener.request.get_method(), 'POST')
        self.assertEqual(opener.request.get_header('Authorization'), 'Bearer capability')
        self.assertEqual(opener.timeout, 60)


if __name__ == '__main__':
    unittest.main()
