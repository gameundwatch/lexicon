#!/usr/bin/env python3
"""UserPromptSubmit hook: name the registered words found in the prompt.

Matches the prompt against `term` and `aliases` of ~/.claude/lexicon/terms.csv
and prompts the lexicon skill. It does not read definitions.
"""
import csv
import json
import re
import sys
from pathlib import Path

CSV_PATH = Path.home() / ".claude" / "lexicon" / "terms.csv"


def contains(prompt: str, word: str) -> bool:
    if word.isascii():
        return re.search(r"(?<![A-Za-z0-9_])" + re.escape(word) + r"(?![A-Za-z0-9_])",
                         prompt, re.IGNORECASE) is not None
    return word in prompt


def main() -> int:
    try:
        prompt = json.load(sys.stdin).get("prompt", "")
    except (json.JSONDecodeError, AttributeError):
        return 0
    if not prompt or not CSV_PATH.exists():
        return 0

    hits = []
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            words = [row.get("term", "")] + (row.get("aliases") or "").split(";")
            if any(w.strip() and contains(prompt, w.strip()) for w in words):
                hits.append(f'{row["term"]} ({row.get("domain", "")})')

    if not hits:
        return 0

    context = ("[lexicon] terms.csv に登録済みの語が発言に含まれる: "
               + ", ".join(hits)
               + "。lexicon スキルで該当行を読んでから応答する。")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "UserPromptSubmit",
        "additionalContext": context,
    }}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
