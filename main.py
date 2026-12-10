#!/usr/bin/env python3
"""Write the competition entry: one funny line excusing being late.

The joke works by starting with a believable premise and then piling on
obstacles that get less and less plausible. "I was on time" sets up a
defensible claim, the GPS reroute sounds like a normal traffic excuse,
and then the list escalates: a parade (plausible), a marathon (unlucky),
and finally a medieval reenactment society's annual joust -- an event so
specific and so far from ordinary traffic that it cannot possibly be a
real detour. The humour comes from the speaker treating that absurd
final obstacle as if it were just another item on the route, and from
the fact that the blame lands on the speaker's own terrible luck and
their GPS, never on anyone else. The deadpan delivery is what sells
it: no wink, no "you won't believe this", just the list. The more
specific the last item is -- not "a festival" but a named society's
annual joust -- the harder it is to picture as ordinary traffic, and
the funnier the claim becomes. One sentence, no explanation, the
escalation does all the work.

The program writes exactly one line to entry.txt in the output
directory: MAKEFUN_OUTPUT_DIR when set, otherwise /output. It validates
the line before writing (exactly one line, non-empty, at most 200
characters) and exits non-zero if validation fails.
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "I was on time until my GPS rerouted me through a parade, "
    "a marathon, and a medieval reenactment society's annual joust."
)


def main() -> int:
    # The line must be a single sentence with no embedded newline,
    # no leading/trailing whitespace, and no trailing blank content.
    if not LINE or "\n" in LINE or "\r" in LINE or LINE != LINE.strip():
        print("error: entry must be exactly one non-empty line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: entry is {len(LINE)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Re-read and re-check what was actually written on disk.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != LINE or len(lines[0]) > MAX_CHARS:
        print("error: written entry failed validation", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
