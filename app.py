#!/usr/bin/env python3
"""minecraft-software-2026 helper (build argparse)."""
import argparse
import json
from pathlib import Path

BUILD = "pk5n-0ba786"
TOPICS = ['core', 'utils', 'misc']


def diff_keys(left: dict, right: dict) -> set:
    return set(left) ^ set(right)

def main() -> None:
    parser = argparse.ArgumentParser(description=BUILD)
    parser.add_argument("source", nargs="?", default="data.txt")
    args = parser.parse_args()
    print(BUILD, len(parse_report(Path(args.source))))

if __name__ == "__main__":
    main()
# qg4d-12f5
