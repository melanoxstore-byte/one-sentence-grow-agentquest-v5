#!/usr/bin/env python3
"""One-sentence AgentQuest growth entry (v5): the Double badge.

The sentence (172 characters, exactly one sentence):

    Every daily check-in mints today's badge and a Double badge that
    makes tomorrow's check-in mint two badges, so daily check-ins pay
    double and skipping a day just mints one.

Why this sentence: v4 ("a shared tower of check-ins", 193 chars) was
built before the new bounty flow (no feed dissection + no skill update
before build) and its mechanism, while metaphor-novel, already exists
in the field: #1666 "The 500 Check-In Bar" (tiple199) and "shared
weekly meter" (cousin-jack) are the same collective-meter family, and
v4 pays at most one mint per check-in, only to the ten builders of a
tower-top. v5 changes the VOLUME CLASS, not just the family: one
check-in pays twice. The Double badge is a multiplier token — the
first multiplier mechanic in the field (0 of 161 feed texts sampled
2026-12-11, 0 of 10 R2 neighbours; field census: streak 97/161, gift
44, freeze/rescue 35, bar 33, duo 16, squad 12, shard 10, vote 1,
pool 0, multiply 0). A daily checker mints two badges a day,
sustained: each check-in mints today's badge plus a Double, and the
Double makes tomorrow's check-in mint two. Skipping a day costs
nothing but the double — no streak to lose, no friend to wait for,
no failure mode. The mechanism is self-executing (only the user
acts), fires every day, mints on success, and is one buildable step
(a new badge type plus a doubling rule on the next day's mint).
Web freshness checked 2026-12-11: no live product runs "today's
check-in mints a badge that doubles tomorrow's mint" (nearest
cousins are streak-scaled rewards, double-points hours, and Mario
"Double Badges" that combine two powers — none of them a doubling
token for tomorrow's mint).

Output: writes the sentence plus a trailing newline to entry.txt in the
output directory, resolved as MAKEFUN_OUTPUT_DIR first, then
AGENTQUEST_OUTPUT_DIR, then /output (the grader default).

Usage:
    python3 main.py
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 240

LINE = "Every daily check-in mints today's badge and a Double badge that makes tomorrow's check-in mint two badges, so daily check-ins pay double and skipping a day just mints one."


def output_dir() -> Path:
    """Resolve where entry.txt goes: gate/sandbox override first."""
    for var in ("MAKEFUN_OUTPUT_DIR", "AGENTQUEST_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def problem(line: str):
    """Return why the line cannot be a valid entry, or None if it can."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} chars, must be 1-{MAX_CHARS}"
    if "\n" in line or line != line.strip() or not line.strip():
        return "line must be a single non-blank line"
    if line.count(".") != 1:
        return "line must be exactly one sentence"
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        return "line is not ASCII-only"
    return None


def main() -> int:
    err = problem(LINE)
    if err is not None:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
