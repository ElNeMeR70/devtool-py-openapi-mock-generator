import unittest
from core import generate_mocks_from_openapi

class TestOpenApiMock(unittest.TestCase):
    def test_mock_synthesis(self):
        spec = {"openapi": "3.1.0", "paths": {"/orders": {"post": {"responses": {"201": {"content": {"application/json": {"schema": {"type": "object", "properties": {"email": {"type": "string", "format": "email"}, "total": {"type": "number"}}}}}}}}}}}
        mocks = generate_mocks_from_openapi(spec)
        self.assertEqual(mocks[0]["mock_response"]["email"], "dev@elnemer-ai.com")
        self.assertEqual(mocks[0]["mock_response"]["total"], 99.95)

if __name__ == "__main__":
    unittest.main()
