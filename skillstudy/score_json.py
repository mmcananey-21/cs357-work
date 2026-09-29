"""Score saved model replies for the Skill Design Study, Pattern 3.

Named score_json.py rather than the assignment's suggested inspect.py, because a
file called inspect.py in the same folder shadows the standard library module
of that name and breaks argparse in every script run from that directory. The
function is still named inspect(), as the page specifies.

Two modes:

    python score_json.py run1.txt
        Verdict on one reply: parses as JSON or not, and what is in it.

    python score_json.py --table ../pattern-runs/bare
        Success rate over every .txt in a folder. Use twice, once for the bare
        prompt folder and once for the schema-constrained folder, to fill the
        two-row table Pattern 3 asks for.

Harness artifacts
-----------------
Running through `opencode run` appends text the model did not write:
`(system-reminder: ...)` or `<system-reminder>...</system-reminder>` blocks.
That is scaffolding, not model behavior, and counting it as a parse failure
would measure the harness instead of the prompt.

So every reply gets two verdicts: `raw`, exactly as captured, and `cleaned`,
with the trailing artifact removed. Report both. The gap between them is itself
a finding worth a sentence in the analysis, and it belongs in the Experimental
Protocol section rather than being quietly smoothed over.

A failed parse is a PASS/FAIL result for the table, not a crash.
"""

import json
import re
import sys
from pathlib import Path

REMINDER_PATTERNS = (
    re.compile(r"\s*\(system-reminder:.*?\)\s*$", re.DOTALL | re.IGNORECASE),
    re.compile(r"\s*<system-reminder>.*?</system-reminder>\s*$",
               re.DOTALL | re.IGNORECASE),
)


def strip_harness(text):
    """Return (cleaned, removed).

    `cleaned` is the reply with trailing system-reminder text taken off.
    `removed` is that artifact, so a caller can show what it actually took off
    instead of guessing at it from a character offset.
    """
    cleaned = text.strip()
    removed = []
    for pattern in REMINDER_PATTERNS:
        match = pattern.search(cleaned)
        if match:
            removed.append(match.group(0).strip())
            cleaned = pattern.sub("", cleaned).strip()
    return cleaned, " ".join(removed)


def parses(text):
    """Return True if text is valid JSON."""
    try:
        json.loads(text)
        return True
    except json.JSONDecodeError:
        return False


def guess_failure(raw):
    """Name the most likely cause of a raw parse failure, for the table."""
    first_line = next((ln for ln in raw.splitlines() if ln.strip()), "")
    if first_line.strip().startswith("```"):
        return "code fence"
    if "'" in raw and '"' not in raw:
        return "single quotes"
    if raw.rstrip().endswith(","):
        return "trailing comma"
    if not parses(strip_harness(raw)[0]):
        try:
            json.loads(raw)
        except json.JSONDecodeError as e:
            return e.msg
    return "harness artifact appended after valid JSON"


def inspect(path):
    """Report whether one saved model reply is valid JSON, and what is in it."""
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            raw = f.read()
    except Exception as e:
        print(f"[inspect:read] {e}")
        return None

    cleaned, removed = strip_harness(raw)
    ok_raw = parses(raw)
    ok_clean = parses(cleaned)

    print(f"{'PASS' if ok_raw else 'FAIL'}: raw capture parses as JSON")
    if not ok_raw:
        print(f"  {'PASS' if ok_clean else 'FAIL'}: cleaned capture parses as JSON")
        if ok_clean:
            print(f"  the difference is harness text appended by opencode, "
                  f"which the model did not write:")
            print(f"  removed: {removed!r}")
        else:
            try:
                json.loads(cleaned)
            except json.JSONDecodeError as e:
                print(f"  raw failure: {e.msg} at line {e.lineno}, "
                      f"column {e.colno}")
                print(f"  the text around it: "
                      f"{cleaned[max(0, e.pos - 40):e.pos + 40]!r}")
        return ok_raw

    data = json.loads(raw)
    print(f"  parsed as {type(data).__name__}")
    if isinstance(data, dict):
        for key, value in data.items():
            kind = type(value).__name__
            if isinstance(value, list):
                print(f"  {key} ({kind} of {len(value)}): {value}")
            else:
                print(f"  {key} ({kind}): {value!r}")
    else:
        print(f"  top level is not an object: {data!r}")
    return True


def table(folder):
    """Print the Pattern 3 success-rate table for one folder of replies."""
    replies = sorted(p for p in Path(folder).glob("*.txt") if p.is_file())
    if not replies:
        print(f"[table] no .txt replies found in {folder}")
        return None

    raw_pass = clean_pass = 0
    print(f"Condition: {folder}")
    for i, reply in enumerate(replies, 1):
        raw = reply.read_text(encoding="utf-8-sig")
        ok_raw = parses(raw)
        ok_clean = parses(strip_harness(raw)[0])
        raw_pass += ok_raw
        clean_pass += ok_clean

        detail = ""
        if ok_raw:
            detail = ""
        elif ok_clean:
            detail = " -- valid JSON, harness text appended after it"
        else:
            detail = f" -- {guess_failure(raw)}"

        print(f"  run {i} ({reply.name}): raw={'yes' if ok_raw else 'no':<3}"
              f" cleaned={'yes' if ok_clean else 'no'}{detail}")

    total = len(replies)
    print(f"  raw parse rate:    {raw_pass}/{total} = {raw_pass / total:.0%}")
    print(f"  cleaned parse rate: {clean_pass}/{total} = {clean_pass / total:.0%}")
    if clean_pass > raw_pass:
        print(f"  ({clean_pass - raw_pass} of these were harness artifacts, "
              f"not model failures)\n")
    else:
        print()
    return clean_pass / total


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
    elif sys.argv[1] == "--table":
        if len(sys.argv) < 3:
            print("usage: python inspect.py --table <folder>")
        else:
            table(sys.argv[2])
    else:
        for target in sys.argv[1:]:
            print(f"=== {target} ===")
            inspect(target)
            print()
