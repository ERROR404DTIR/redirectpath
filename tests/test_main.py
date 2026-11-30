import unittest
from main import validate_url, Recorder
class RedirectPathTests(unittest.TestCase):
    def test_rejects_relative_url(self):
        with self.assertRaises(ValueError): validate_url("/about")
    def test_accepts_https(self): validate_url("https://example.com/path")
    def test_recorder_starts_empty(self): self.assertEqual(Recorder(5).steps, [])
if __name__=="__main__": unittest.main()
