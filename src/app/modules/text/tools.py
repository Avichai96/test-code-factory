"""Pure text operations behind the text routes."""

import re

SLUG_SEPARATOR_PATTERN = re.compile(r"[^a-z0-9]+")
WORD_PATTERN = re.compile(r"[A-Za-z0-9']+")


class TextTools:
    """Small string helpers; each one is a pure function of its input."""

    @staticmethod
    def slugify(text: str) -> str:
        return SLUG_SEPARATOR_PATTERN.sub("-", text.lower()).strip("-")

    @staticmethod
    def word_count(text: str) -> int:
        return len(WORD_PATTERN.findall(text))

    @staticmethod
    def is_palindrome(text: str) -> bool:
        letters = [char for char in text.lower() if char.isalnum()]
        return letters == letters[::-1]

    @staticmethod
    def reverse(text: str) -> str:
        return text[::-1]

    @staticmethod
    def upper(text: str) -> str:
        return text.upper()

    @staticmethod
    def lower(text: str) -> str:
        return text.lower()


    def stats(text: str) -> tuple[int, int, int]:
        """Return the whitespace-separated words, characters and lines of the text."""
        return len(text.split()), len(text), len(text.splitlines())
