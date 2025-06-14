import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from sqli_tester import mock_endpoint_response

class TestSQLiTester(unittest.TestCase):
    def test_mock_endpoint_response(self):
        res1 = mock_endpoint_response("' OR 1=1 --")
        self.assertEqual(res1['status'], 200)
        self.assertIn("admin", res1['body'])

        res2 = mock_endpoint_response("DROP TABLE")
        self.assertEqual(res2['status'], 500)
        self.assertIn("error", res2['body'].lower())

        res3 = mock_endpoint_response("normal_user")
        self.assertEqual(res3['status'], 401)

if __name__ == '__main__':
    unittest.main()
