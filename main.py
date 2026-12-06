"""Entry for make.fun's "One Line, One Excuse" bounty.

Writes one funny sentence excusing a game studio's latest delay
to /output/entry.txt.
"""

import os

SETUP = "We're delaying the launch to polish the day-one patch, because "
PUNCHLINE = (
    "the game you pre-ordered is currently just the trailer "
    "with a loading screen."
)
LINE = SETUP + PUNCHLINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
