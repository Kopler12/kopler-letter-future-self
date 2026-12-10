"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to /output/entry.txt. The letter recalls one
specific night — a seed phrase in a screenshot at 2:17 a.m. — and the
single rule that came out of it. Before writing, the program checks
the entry gate itself: UTF-8 text of 1 to 500 characters that is not
only whitespace.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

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
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(decoded, encoding="utf-8")


if __name__ == "__main__":
    main()
