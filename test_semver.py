import unittest
from semver import compare

class SemverTests(unittest.TestCase):
    def test_core(self):
        self.assertEqual(compare("2.0.0", "1.10.99"), 1)

    def test_release_vs_prerelease(self):
        self.assertEqual(compare("1.0.0-rc.1", "1.0.0"), -1)

    def test_numeric_and_alpha(self):
        self.assertEqual(compare("1.0.0-beta.2", "1.0.0-beta.11"), -1)
        self.assertEqual(compare("1.0.0-9", "1.0.0-abc"), -1)

    def test_build_ignored(self):
        self.assertEqual(compare("1.0.0+2026.001", "1.0.0+other"), 0)

    def test_prefix(self):
        self.assertEqual(compare("1.0.0-alpha", "1.0.0-alpha.1"), -1)

    def test_invalid(self):
        for v in ("1.0", "01.0.0", "1.0.0-01", "1.0.0+", "v1.0.0"):
            with self.subTest(v=v), self.assertRaises(ValueError):
                compare(v, "1.0.0")

if __name__ == "__main__":
    unittest.main()
