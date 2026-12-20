import codecs
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
HEAD = "build,device,android,check,status,notes\n"


class PlaytestCLITest(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / "playtest.py"), *map(str, args)],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
            check=False,
        )

    def run_csv(self, expected, data):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "results.csv"
            path.write_text(data, encoding="utf-8")
            result = self.run_cli(path)
        self.assertEqual(expected, result.returncode, result.stderr)
        return result

    def test_demo_matches_report(self):
        result = self.run_cli("demo.csv")
        self.assertEqual(0, result.returncode)
        self.assertEqual((ROOT / "demo-report.md").read_text(encoding="utf-8"), result.stdout)

    def test_strict_returns_one_and_still_renders(self):
        result = self.run_cli("demo.csv", "--strict")
        self.assertEqual(1, result.returncode)
        self.assertIn("Needs follow-up", result.stdout)

    def test_invalid_status_and_duplicate(self):
        bad = self.run_csv(2, HEAD + "v1,test,14,start,maybe,\n")
        self.assertIn("invalid status", bad.stderr)
        duplicate = self.run_csv(2, HEAD + "v1,test,14,start,pass,\n" * 2)
        self.assertIn("duplicate check", duplicate.stderr)

    def test_malformed_records(self):
        for data in ("other,header\n", HEAD + "v2,test,13,check,skipped\n", HEAD,
                     HEAD + 'v2,test,13,check,pass,"unfinished'):
            with self.subTest(data=data):
                self.run_csv(2, data)

    def test_utf8_bom_and_markdown_escaping(self):
        data = codecs.BOM_UTF8.decode("utf-8") + HEAD + 'v9,उदाहरण,14,start,FAIL,"control | <key>\nnext line"\n'
        result = self.run_csv(0, data)
        self.assertIn("उदाहरण", result.stdout)
        self.assertIn("control &#124; &lt;key&gt; next line", result.stdout)

    def test_output_is_created_but_never_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.md"
            result = self.run_cli("demo.csv", "--output", path)
            self.assertEqual(0, result.returncode)
            self.assertIn("Android playtest report", path.read_text(encoding="utf-8"))
            path.write_text("keep me", encoding="utf-8")
            self.assertEqual(2, self.run_cli("demo.csv", "--output", path).returncode)
            self.assertEqual("keep me", path.read_text(encoding="utf-8"))

    def test_all_clear_and_strict_exit(self):
        res = self.run_csv(0, HEAD + "v1,d,14,START-01,PASS,\n")
        self.assertIn("No failed or blocked results", res.stdout)


if __name__ == "__main__":
    unittest.main()
