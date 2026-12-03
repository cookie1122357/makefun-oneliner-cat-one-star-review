"""One-Star Review, Written by the Cat — a house cat reviews its owner's home office."""

import os

ENTRY = "One star. Human types all day, feeds me whenever he remembers, and calls the sunny spot on his keyboard his office."
LIMIT = 130


def run():
    text = ENTRY.strip()
    assert text and len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    assert len(text.split()) <= 25, "entry should stay around 20 words, got %d" % len(text.split())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
