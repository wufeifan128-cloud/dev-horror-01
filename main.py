"""The One-Sentence Dev Horror Story entry point.

Writes one single-sentence developer horror story to the output file,
with no trailing newline. The story names a real dev nightmare (an
rm -rf in the wrong folder on a database with no backup) and lands the
scare with a chilling payoff: six years of customer data gone in
eleven seconds.
"""

from pathlib import Path

STORY = (
    "The production database had no backup, so when I typed rm -rf "
    "in the wrong folder, six years of customer data vanished in "
    "eleven seconds."
)


def _check(text: str) -> None:
    # 校验：非空（去空白后仍有内容）、单行、恰好一个句号结尾、1-200 字符
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")


def main() -> None:
    _check(STORY)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
