"""The Office One-Liner Open.

Writes one short joke about office life for the make.fun bounty of the
same name: a twist the setup earns, in a voice that sounds like a real
coworker, and no stock line everyone has already heard in a meeting.
The setup promises a smooth ritual ("no blockers"); the punchline is
that the ritual itself is where the blocker is found.
"""

import os

LINE = (
    "Our standup is the only meeting where fifteen people say "
    "'no blockers' and then spend forty minutes discovering the blocker."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
