"""The elevator explains itself.

One line, first person, 137 characters: a specific machine with a specific
grudge (8B and the door-close button), and the punchline held to the end.
Writes the line to /output/entry.txt for make.fun's one-line bounty
"The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors".
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os

LINE = (
    "I stopped between 7 and 8 because 8B has been pressing the door-close "
    "button like he's defusing a bomb, and frankly, I want him to sweat."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1..160 characters; fail loudly here
    # rather than ship a line the scorer would mark invalid.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
