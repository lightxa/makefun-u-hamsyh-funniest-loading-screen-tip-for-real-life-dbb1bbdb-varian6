"""Loading screen tip for surviving everyday adult life.

One sentence, second person, fake helpful, with a single clean turn
that lands on the final number.
"""

import os


def opening() -> str:
    """Fake helpful loading screen voice, addressed to the player."""
    return "Tip: when your phone hits 1%"


def setting() -> str:
    """The concrete adult indignity: a packed airport, no free outlet."""
    return "in a packed airport, every outlet is taken"


def punchline() -> str:
    """The turn: the outlet hog is in no danger at all."""
    return "by someone peacefully charging at exactly 87%."


def build_entry() -> str:
    """Assemble the single sentence from its three beats."""
    return f"{opening()} {setting()} {punchline()}"


def validate(entry: str) -> None:
    """Enforce the gate: one sentence, at most 25 words, 1 to 160 chars."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry length {len(entry)} outside 1..160")
    if len(entry.split()) > 25:
        raise ValueError(f"entry has {len(entry.split())} words, over 25")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def write_entry(entry: str) -> str:
    """Write to /output/entry.txt, falling back to a local output folder."""
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(entry)
            return target
        except OSError:
            continue
    raise OSError("could not write entry to any output path")


def main() -> None:
    entry = build_entry()
    validate(entry)
    write_entry(entry)


if __name__ == "__main__":
    main()
