#!/usr/bin/env python3
"""Age-specific nutrition guidance for sporty kids."""

from __future__ import annotations

import argparse
import logging

from logging_config import configure_logging
from renderers import BOLD, RED, RESET, render_terminal
from repository import load_guidance
from service import pick_group

logger = logging.getLogger("sporty.cli")


def prompt_for_age() -> int | None:
    print("\n" + "=" * 60)
    print(f"{BOLD}SPORTY KIDS NUTRITION GUIDE{RESET}")
    print("=" * 60)
    print(f"\nThis app contains {BOLD}3 age groups{RESET}:")
    print("  • 5-9 years (Under 10)")
    print("  • 10-12 years (Pre-teens)")
    print("  • 13-19 years (Teenagers)")
    print("\nEnter the desired age to see recommendations for sporty kids.")
    print("=" * 60)

    try:
        age_input = input(f"\n{BOLD}Enter child's age:{RESET} ")
        age = int(age_input)
        logger.info("Collected age from interactive prompt: %s", age)
        return age
    except (ValueError, KeyboardInterrupt):
        logger.warning("Invalid interactive input received for age prompt")
        print(f"\n{RED}Invalid input. Please enter a number.{RESET}\n")
        return None


def main() -> None:
    configure_logging()

    parser = argparse.ArgumentParser(description="Age-specific guidance for sporty kids.")
    parser.add_argument("--age", type=int, help="Child's age in years (optional).")
    args = parser.parse_args()

    age = args.age if args.age is not None else prompt_for_age()
    if args.age is not None:
        logger.info("Received age from CLI argument: %s", args.age)

    if age is None:
        logger.warning("No valid age provided; exiting")
        return

    try:
        guidance_list = load_guidance()
        guidance = pick_group(age, guidance_list)
    except ValueError as exc:
        logger.warning("User-facing validation error for age %s: %s", age, exc)
        print(f"{RED}{exc}{RESET}")
        return
    except FileNotFoundError as exc:
        logger.error("Could not load nutrition data: %s", exc)
        print(f"{RED}Nutrition data file is missing.{RESET}")
        return
    except Exception as exc:
        logger.error("Unexpected data problem: %s", exc)
        print(f"{RED}Unable to load nutrition guidance data.{RESET}")
        return

    logger.info("Selected guidance group '%s' for age %s", guidance.label, age)
    print()
    print(render_terminal(guidance))


if __name__ == "__main__":
    main()
