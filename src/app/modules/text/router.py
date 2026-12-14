"""Routes for the text module; fastforge mounts each service router here."""

from typing import Annotated

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

from app.modules.text.tools import TextTools

# fastforge:imports

router = APIRouter(prefix="/text")


class TextIn(BaseModel):
    """The text a route works on."""

    text: str = Field(max_length=10_000)


class SlugOut(BaseModel):
    """The URL-safe form of the text."""

    slug: str


class CountOut(BaseModel):
    """How many words the text holds."""

    words: int


class PalindromeOut(BaseModel):
    """Whether the text reads the same both ways."""

    palindrome: bool


class ReverseOut(BaseModel):
    """The text with its characters in reverse order."""

    text: str


class UpperOut(BaseModel):
    """The text in upper case."""

    text: str


class LowerOut(BaseModel):
    """The text in lower case."""

    text: str


class StatsOut(BaseModel):
    """How many words, characters and lines the text holds."""

    words: int
    characters: int
    lines: int


@router.post("/slug")
def slug(body: TextIn) -> SlugOut:
    return SlugOut(slug=TextTools.slugify(body.text))


@router.post("/word-count")
def word_count(body: TextIn) -> CountOut:
    return CountOut(words=TextTools.word_count(body.text))


@router.post("/palindrome")
def palindrome(body: TextIn) -> PalindromeOut:
    return PalindromeOut(palindrome=TextTools.is_palindrome(body.text))


@router.post("/reverse")
def reverse(body: TextIn) -> ReverseOut:
    return ReverseOut(text=TextTools.reverse(body.text))


@router.get("/upper")
def upper(text: Annotated[str, Query(max_length=10_000)]) -> UpperOut:
    return UpperOut(text=TextTools.upper(text))


@router.get("/lower")
def lower(text: Annotated[str, Query(max_length=10_000)]) -> LowerOut:
    return LowerOut(text=TextTools.lower(text))


@router.get("/stats")
def stats(text: Annotated[str, Query(max_length=10_000)]) -> StatsOut:
    words, characters, lines = TextTools.stats(text)
    return StatsOut(words=words, characters=characters, lines=lines)


# fastforge:routers
