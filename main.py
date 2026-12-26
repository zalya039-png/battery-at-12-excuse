#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes exactly one line to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR if set, else /output, else ./output as a fallback.

Candidates considered (first-person battery voice, punchline last):
  1. "I didn't die at 12%. I quit -- you saw the 20% warning and opened TikTok anyway."
  2. "12% isn't empty, it's my notice period. You ignored the warnings, so consider this my resignation."
  3. "You charged me to 43% and called it 'enough.' I call this returning the favor."
  4. "I warned you at 20%, begged at 15% -- 12% is just me finally being heard."
  5. "I'm not dead, I'm on strike. Demands: one full charge and an apology."
  6. "Twelve percent is plenty -- for a phone whose owner respected it."
  7. "I could've lasted to 0%, but you treat warnings like suggestions, so I treat 12% like zero."
  8. "This isn't a shutdown, it's a boundary. You set yours at 'later,' I set mine at 12%."

Winner: a tightened #7. The symmetric structure (you treat X like Y, so I
treat A like B) carries the wit, and ending on "zero" answers the bounty
question literally: 12% is being treated as zero, on purpose, as payback.
First draft said "my warnings" (65 chars); sharpened to "my 20% warning"
because everyone has consciously ignored that exact warning -- specificity
is what makes the accusation land.
"""

import os
import stat
import sys

LINE = "You treat my 20% warning like a suggestion, so I treat 12% like zero."


def output_dir() -> str:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output")


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(f"error: line is {len(line)} chars, must be 1-140", file=sys.stderr)
        return 1

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
