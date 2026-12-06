"""One Line, One Excuse (u-gendhis-one-line-one-excuse-cf344000).

One funny sentence giving an excuse for why a game studio delayed its
biggest game yet again. The program's whole job is to write that line to
/output/entry.txt.
"""

import os

LINE = (
    "Our biggest game is delayed again because the autosave is so "
    "aggressive it keeps overwriting the release date with an earlier one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check against the competition gate: 1-200 chars, not only
    # whitespace. Fail loudly instead of shipping an invalid entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written) <= 200 and written.strip()):
        raise SystemExit("entry.txt fails the gate: %r" % written)
    if "\n" in written or "\r" in written:
        raise SystemExit("entry.txt must be exactly one line: %r" % written)
    if written != LINE:
        raise SystemExit("entry.txt does not match the chosen line")
    if written.count(".") != 1:
        raise SystemExit("entry.txt must be exactly one sentence: %r" % written)


if __name__ == "__main__":
    main()
