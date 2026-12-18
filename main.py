# One Line: The Funniest Excuse for Being Late to Work
# Task limit: one line, at most 160 characters (gate: 1-500 characters).
# The program writes exactly that line, with no trailing newline.

from pathlib import Path
import os


def excuse_text() -> str:
    # Revised: concrete count up front, and the punchline lands last —
    # a whole workday dreamed through, then late for the real one.
    app = "Meet SnoozePro: the alarm app so gentle"
    hook = "I snoozed it nine times, dreamed a full workday,"
    punchline = "and still woke up late for the real one."
    return f"{app} {hook} {punchline}"


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    output_path().write_text(excuse_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
