from __future__ import annotations

import unittest

from repository import load_guidance
from renderers import render_terminal


class RenderTerminalTests(unittest.TestCase):
    def test_renders_expected_sections(self) -> None:
        guidance = load_guidance()[0]

        output = render_terminal(guidance)

        self.assertIn("Under 10", output)
        self.assertIn("FOCUS", output)
        self.assertIn("KEY NUTRIENTS", output)
        self.assertIn("SNACK IDEAS", output)
        self.assertIn("RED FLAGS", output)


if __name__ == "__main__":
    unittest.main()
