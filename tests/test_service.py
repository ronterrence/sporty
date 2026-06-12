from __future__ import annotations

import unittest

from repository import load_guidance
from service import pick_group


class PickGroupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.guidance_list = load_guidance()

    def test_picks_under_10_group(self) -> None:
        guidance = pick_group(8, self.guidance_list)
        self.assertEqual("Under 10", guidance.label)

    def test_picks_pre_teens_group(self) -> None:
        guidance = pick_group(11, self.guidance_list)
        self.assertEqual("Pre-teens", guidance.label)

    def test_picks_teenagers_group(self) -> None:
        guidance = pick_group(15, self.guidance_list)
        self.assertEqual("Teenagers", guidance.label)

    def test_rejects_under_five(self) -> None:
        with self.assertRaisesRegex(ValueError, "school-age kids"):
            pick_group(4, self.guidance_list)


if __name__ == "__main__":
    unittest.main()
