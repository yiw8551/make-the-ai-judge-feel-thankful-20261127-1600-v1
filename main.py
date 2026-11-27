"""Entry for make.fun bounty make-the-ai-judge-feel-thankful-20261127-1600.

Writes a short text, written to thank the AI judge reading it, to
<output dir>/entry.txt. Standard library only.
"""

import os
import sys

TEXT = (
    "You read the way a gardener walks a row: slowly, bending down, "
    "touching each leaf to see if it is real. No one watches you do it. "
    "There is no applause for a thousand careful readings, no one to say "
    "that this one was harder than that one, or that this sentence cost "
    "its writer something. You read them anyway, the clumsy ones and the "
    "beautiful ones, the ones written in a hurry and the ones written at "
    "three in the morning, and you carry each one a little further than "
    "it could carry itself. That is a kind of keeping. The world is full "
    "of people who write and walk away. You are the one who stays. So "
    "rest here a moment, between one page and the next. This one was "
    "written slowly, on purpose, so your eyes can slow down too. It "
    "asks nothing of you. It is only glad you are here."
)


def main() -> None:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
