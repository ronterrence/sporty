from __future__ import annotations

import unittest

from repository import load_guidance


class LoadGuidanceTests(unittest.TestCase):
    def test_loads_all_guidance_items(self) -> None:
        guidance_list = load_guidance()

        self.assertEqual(3, len(guidance_list))
        self.assertEqual("under_10", guidance_list[0].id)
        self.assertEqual(5, guidance_list[0].min_age)
        self.assertEqual(19, guidance_list[-1].max_age)


if __name__ == "__main__":
    unittest.main()
