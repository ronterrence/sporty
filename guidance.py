from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Guidance:
    id: str
    label: str
    min_age: int
    max_age: int
    focus: list[str]
    key_nutrients: list[str]
    daily_habits: list[str]
    snack_ideas: list[str]
    red_flags: list[str]

    @property
    def age_range(self) -> str:
        return f"{self.min_age}–{self.max_age} years (roughly)"

    def matches_age(self, age: int) -> bool:
        return self.min_age <= age <= self.max_age
