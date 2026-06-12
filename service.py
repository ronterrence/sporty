from __future__ import annotations

from guidance import Guidance


MIN_AGE = 5


def validate_age(age: int) -> None:
    if age < MIN_AGE:
        raise ValueError("This guide is aimed at school-age kids (5+). Consult a pediatrician.")


def pick_group(age: int, guidance_list: list[Guidance]) -> Guidance:
    validate_age(age)

    for guidance in guidance_list:
        if guidance.matches_age(age):
            return guidance

    raise LookupError(f"No guidance configured for age {age}.")
