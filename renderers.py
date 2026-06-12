from __future__ import annotations

from guidance import Guidance

# ANSI Color codes for terminal output
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"


def render_terminal(guidance: Guidance) -> str:
    line = "=" * 72
    parts = [
        line,
        f"{BOLD}{guidance.label}  |  {guidance.age_range}{RESET}",
        line,
        "",
        f"{BOLD}FOCUS{RESET}",
        *[f" - {item}" for item in guidance.focus],
        "",
        f"{BOLD}KEY NUTRIENTS (food-first){RESET}",
        *[f" - {item}" for item in guidance.key_nutrients],
        "",
        f"{BOLD}DAILY HABITS{RESET}",
        *[f" - {item}" for item in guidance.daily_habits],
        "",
        f"{BOLD}SNACK IDEAS{RESET}",
        *[f" - {item}" for item in guidance.snack_ideas],
        "",
        f"{RED}{BOLD}RED FLAGS (talk to a pediatrician / sports dietitian){RESET}",
        *[f"{RED} - {item}{RESET}" for item in guidance.red_flags],
        "",
        "Simple rule of thumb:",
        "  Each main meal: 1) a protein  2) a carb  3) a fruit/veg  4) a calcium option",
        line,
    ]
    return "\n".join(parts)
