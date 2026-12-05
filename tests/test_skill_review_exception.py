# carries: skills/i-have-adhd/SKILL.md, .cursor/skills/i-have-adhd/SKILL.md
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "skills" / "i-have-adhd" / "SKILL.md"
CURSOR = ROOT / ".cursor" / "skills" / "i-have-adhd" / "SKILL.md"

# Work item g9#2 ("已定" item 1) fixes the item 7 line whole: this text, as
# one line, ASCII only (a straight quote in "rule 9's"), ending in one
# period. The comparison is byte-for-byte, so a folded line, a smart
# quote, a dropped "7. " prefix or a trailing space all fail. The newline
# bounds pin a full line, not a fragment of a longer one.
REVIEW_EXCEPTION_LINE = b"7. Design or architecture review. Lead with the verdict: approve, approve with changes, or reject. Then the blocking findings, highest risk first, each naming where (file, section or component) and the change it needs. Non-blocking notes go last, under rule 9's cap."
ITEM7_FULL_LINE = b"\n" + REVIEW_EXCEPTION_LINE + b"\n"

# Item 6 exactly as it reads at the change's base (480e12e), quoted from
# that file: the append must not disturb the existing exceptions.
ITEM6_LINE = b'6. A rule fights the harness. Inside an agent harness, the system prompt outranks this skill: announce a tool call when the harness requires it, do the work instead of asking "want me to," point time estimates at whoever executes the steps. Same principle as 5: the constraint wins, the shape stays.'
ITEM6_FULL_LINE = b"\n" + ITEM6_LINE + b"\n"

SECTION_HEADING = b"## When to break the rules"


class SkillReviewExceptionTest(unittest.TestCase):
    def test_review_exception_line_in_canonical_skill(self):
        self.assertIn(ITEM7_FULL_LINE, CANONICAL.read_bytes())

    def test_review_exception_placement(self):
        data = CANONICAL.read_bytes()
        # items 1-6 stay: item 6 keeps its original full line
        self.assertIn(ITEM6_FULL_LINE, data)
        # item 7 sits inside the section, after item 6
        self.assertNotEqual(data.find(ITEM7_FULL_LINE), -1,
                            "item 7 line missing from the canonical copy")
        section = data.find(SECTION_HEADING)
        item6 = data.find(ITEM6_FULL_LINE)
        item7 = data.find(ITEM7_FULL_LINE)
        next_section = data.find(b"\n## ", section)
        self.assertTrue(section < item6 < item7 < next_section,
                        "item 7 must follow item 6 inside the section")

    def test_cursor_copy_is_byte_identical(self):
        canonical = CANONICAL.read_bytes()
        cursor = CURSOR.read_bytes()
        self.assertIn(ITEM7_FULL_LINE, cursor,
                      "the cursor mirror must carry the item 7 line")
        self.assertEqual(canonical, cursor)


if __name__ == "__main__":
    unittest.main()
