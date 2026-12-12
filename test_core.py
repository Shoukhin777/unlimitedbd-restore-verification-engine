# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_plan(self):
        self.assertEqual(run(E)["expected_bytes"],3)
    def test_success(self):
        from core import verify
        with tempfile.TemporaryDirectory() as td:(Path(td)/"demo.txt").write_bytes(b"abc");self.assertTrue(verify(E,td)["complete"])
    def test_corrupt(self):
        from core import verify
        with tempfile.TemporaryDirectory() as td:(Path(td)/"demo.txt").write_bytes(b"xyz");self.assertEqual(verify(E,td)["files"][0]["state"],"digest_mismatch")
    def test_missing(self):
        from core import verify
        with tempfile.TemporaryDirectory() as td:self.assertEqual(verify(E,td)["files"][0]["state"],"missing")
    def test_extra(self):
        from core import verify
        with tempfile.TemporaryDirectory() as td:(Path(td)/"demo.txt").write_bytes(b"abc");(Path(td)/"extra.txt").touch();self.assertFalse(verify(E,td)["complete"])
    def test_traversal(self):
        d=copy.deepcopy(E);d["files"][0]["path"]="../bad";self.assertRaises(ValueError,run,d)
