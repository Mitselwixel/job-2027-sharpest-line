#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes a single sharp line about a bomb-disposal technician's job in 2027
to /output/entry.txt.

Gate (from the bounty rules): the sealed scorer requires /output/entry.txt
to be UTF-8 text of 1 to 140 characters, one line, one sentence. The
previous line was 156 characters and failed the gate (Valid=0, no rate,
NULL score in R2); this line is 134.
"""

import os
import stat

LINE = (
    "In 2027 the bomb tech holds his breath on the last wire: "
    "the AI defuses a thousand bombs an hour and never prays "
    "it cut the right one."
)


def main() -> None:
    line = LINE.strip()
    # Hard contract from the bounty gate: exactly one line, one sentence,
    # 1-140 characters.
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must not contain carriage returns"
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
