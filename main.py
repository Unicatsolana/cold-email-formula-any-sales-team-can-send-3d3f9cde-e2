#!/usr/bin/env python3
"""Write the reusable cold email formula entry (e2) to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if needed.
The entry is validated as non-blank UTF-8 text of at most 1000 characters
including the trailing newline written to the file.
"""

import sys
from pathlib import Path

ENTRY = """Fill each [bracket] with one real detail (e.g. [trigger] = "hiring 3 AEs"); delete this line.
SUBJECTS (pick 1):
1. [Name] — idea for [Company]
2. [Company]'s [trigger] and [pain]
3. how [peer] cut [pain] [metric: by 31%]
4. [pain] at [Company]?
5. 2-min [pain] breakdown for [Company]

Hi [Name] — saw [specific detail: your post on X / 3 new hires / the new-city launch]. Teams at that point usually feel [pain] first, because [concrete cost: reps chase stale leads by hand].

[Product] fixes that one step: [peer] went from [before] to [after] in [timeframe], without [usual hassle: ripping out your current tool / adding headcount]. No peer yet? Use your own best [metric].

Worth sending the 2-minute breakdown of how they did it? Reply "send" and it's yours — no call unless you ask.

— [Your name], [Product]

FOLLOW-UP (day 3, same thread):
[Name] — one thing I left out: [new detail or result]. Still want the breakdown? Reply "send", or "later" and I'll close this out.

— [Your name]"""


def main() -> int:
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    # Gate: /output/entry.txt must be 1..1000 characters. We write ENTRY
    # plus one trailing newline, so ENTRY itself may be at most 999.
    if len(ENTRY) + 1 > 1000:
        raise ValueError(
            f"entry is {len(ENTRY) + 1} characters with newline; limit is 1000"
        )
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for marker in ("SUBJECTS", "FOLLOW-UP", "[Name]", "[Company]", "[Product]"):
        if marker not in ENTRY:
            raise ValueError(f"entry is missing required component: {marker}")
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    if len(sys.argv) > 1 and not sys.argv[1].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"FAIL: output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000, f"output must be 1-1000 characters, got {len(text)}"
    assert text.strip(), "output must not be blank"
    output_path.write_bytes(text.encode("utf-8"))
    print(f"wrote {output_path} ({len(ENTRY)} chars + newline)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
