#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — entry program.

Writes one single line (one sentence, 1-140 UTF-8 characters) to
/output/entry.txt: a prediction about what AI does to one specific job
in 2027. Stdlib only, no network, no arguments.

The line: a pharmacist in 2027. The insider detail is the decimal
point — a misplaced decimal is the classic 10x dosing error, the one
thing a pharmacist double-checks on every script. The AI fills a
thousand scripts an hour and feels nothing when one is wrong, so the
human still checks. That is the accountable moment the bounty asks
for: who signs, who worries, who answers when the confident output
kills someone.
"""

import os
import stat

LINE = (
    "In 2027 the pharmacist still checks the decimal point: "
    "the AI can fill a thousand scripts an hour and never worries "
    "about the one it kills."
)


def main() -> None:
    line = LINE.strip()
    # Hard contract: exactly one line, one sentence, 1-140 characters.
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must not contain carriage returns"
    assert line == LINE.strip(), "entry must have no hidden whitespace"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # /output may not exist yet in the grader sandbox, or may exist as
    # something unexpected: refuse loudly instead of writing nowhere.
    assert os.path.isdir(out_dir), f"output dir {out_dir!r} is not a directory"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # The grader reads outputs as another user: the file must be
    # world-readable. (Never chmod the /output directory itself.)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read-back gate: the file on disk must be exactly the line plus one
    # trailing newline — no embedded newline, no missing/extra newline —
    # and world-readable, or the entry is invalid.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt must be the line plus exactly one newline"
    mode = stat.S_IMODE(os.stat(path).st_mode)
    assert mode == 0o644, f"entry.txt mode is {mode:03o}, must be 0644"
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
