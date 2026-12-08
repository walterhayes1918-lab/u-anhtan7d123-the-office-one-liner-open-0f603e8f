"""The Office One-Liner Open.

Writes one short joke about office life for the make.fun bounty of the
same name: a twist the setup earns, in a voice that sounds like a real
coworker, and no stock line everyone has already heard in a meeting.
The setup is the universal password-rotation ritual; the punchline is
the incrementing digit -- the new password is the old one with a 2,
and in three months it will be the old one with a 3.
"""

import os

LINE = (
    "IT made me reset my password again, so my new one is the old one "
    "with a 2 at the end. In three months it will be the old one with a 3."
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
