import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONF = ROOT / ".polyforge" / "verify-scope.conf"

# Work item g9#1 ("已定" item 1) fixes the whole file: these four lines, in
# this order, ASCII, each line ending in one LF (one LF after the last line
# too). The comparison is byte-for-byte, so a swapped or dropped fast_gate
# line, an extra key, CRLF endings, or a missing trailing LF all fail.
EXPECTED = (
    b"stack=none\n"
    b"fast_gate=python3 -m unittest discover -s tests\n"
    b"fast_gate=cmp skills/i-have-adhd/SKILL.md .cursor/skills/i-have-adhd/SKILL.md\n"
    b"micro_path=README.md\n"
)


class VerifyScopeTest(unittest.TestCase):
    def test_scope_matches_ticket(self):
        self.assertTrue(CONF.is_file(), f"{CONF} is missing")
        self.assertEqual(EXPECTED, CONF.read_bytes())


if __name__ == "__main__":
    unittest.main()
