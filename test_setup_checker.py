import subprocess
import unittest
from setup_checker import TOOLS, check_tools


class CheckerTests(unittest.TestCase):
    def test_missing_tools(self):
        results = check_tools(which=lambda _: None)
        self.assertTrue(all(r["status"] == "missing" for r in results))
        self.assertEqual(len(results), len(TOOLS))

    def test_installed_tools(self):
        def run(command, **kwargs):
            return subprocess.CompletedProcess(command, 0, stdout="v1.0\n", stderr="")
        results = check_tools(which=lambda name: name, run=run)
        self.assertTrue(all(r["version"] == "v1.0" for r in results))

    def test_version_on_stderr(self):
        def run(command, **kwargs):
            return subprocess.CompletedProcess(command, 0, stdout="", stderr="Java version 21\nMore details")
        results = check_tools(which=lambda name: name, run=run)
        self.assertTrue(all(r["version"] == "Java version 21" for r in results))

    def test_failed_version(self):
        def run(command, **kwargs):
            raise subprocess.TimeoutExpired(command, 5)
        results = check_tools(which=lambda name: name, run=run)
        self.assertTrue(all(r["status"] == "version unavailable" for r in results))


if __name__ == "__main__":
    unittest.main()
