"""A one-star review of a work-from-home setup, written by the cat.

The cat has three complaints: the human types all day, feeds on a
schedule only the human understands, and treats the sunny patch of the
keyboard as an office. The class below keeps the review, counts its
words, and files it.
"""

import os
from pathlib import Path


class CatReview:
    """One short review plus the arithmetic that keeps it inside the gate."""

    LIMIT_CHARS = 130
    LIMIT_WORDS = 21

    def __init__(self, wording):
        self.wording = wording

    def word_total(self):
        return len(self.wording.split())

    def fits(self):
        return (
            0 < len(self.wording) <= self.LIMIT_CHARS
            and self.word_total() <= self.LIMIT_WORDS
            and self.wording == self.wording.strip()
            and self.wording.startswith("One star.")
        )

    def file(self):
        if not self.fits():
            raise ValueError(
                f"review is {len(self.wording)} chars / "
                f"{self.word_total()} words, over the limit"
            )
        folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(self.wording, encoding="utf-8")
        return destination


REVIEW = CatReview(
    "One star. Human types all day, feeds me whenever he remembers, and calls the sunny spot on his keyboard his office."
)


if __name__ == "__main__":
    saved = REVIEW.file()
    print(f"cat review ({REVIEW.word_total()} words) saved to {saved}")
