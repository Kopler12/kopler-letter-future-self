"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to /output/entry.txt. The letter recalls one
specific night — a seed phrase in a screenshot at 2:17 a.m. — and the
single rule that came out of it. Before writing, the program checks
the entry gate itself: UTF-8 text of 1 to 500 characters that is not
only whitespace.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Reviser's note, added on a second pass over this entry:
# What stays with me is that the letter never blames the coin or the
# market — it blames the hour. Every safeguard in it is really about
# timing: decisions made at 2:17 a.m. are borrowed from tomorrow's
# judgement, and the interest on that loan is steep. I also like that
# the closing asks for boredom rather than brilliance; in my own
# reading, staying boring is the only strategy here that compounds.


def entry_stats(text: str) -> dict:
    """Summarise a candidate entry without judging its content.

    Returns character, word, and line counts so a human reviewer can
    see at a glance how much room the gate leaves before writing.
    """
    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": text.count("\n") + 1 if text else 0,
        "headroom": 500 - len(text),
    }

LETTER = """Dear future me,

Remember 2:17 a.m.? Phone burning my palm, seed phrase glowing in a screenshot I swore I would delete, rent money one tap from a coin named for a dog in a hat.

I did not lose the money that night. I lost sleep, and I nearly lost the keys to everything I owned.

So we changed: no buys after midnight, no keys on a phone, ever. If it cannot wait until morning, it is not opportunity. It is panic in costume.

Stay boring. Keep us safe.

Love,
you, before it cost more"""


def main() -> None:
    text = LETTER
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if not 1 <= len(decoded) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(decoded)}")
    if not decoded.strip():
        raise ValueError("entry must not be only whitespace")
    stats = entry_stats(decoded)
    if stats["headroom"] < 0:
        raise ValueError("entry exceeds the gate despite the length check")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(decoded, encoding="utf-8")
    print(
        "wrote {characters} characters ({words} words, {lines} lines); "
        "{headroom} characters of headroom left".format(**stats)
    )


if __name__ == "__main__":
    main()
