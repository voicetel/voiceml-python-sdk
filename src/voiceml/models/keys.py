"""API Keys (``/Keys``), including the secret returned only at creation."""

from __future__ import annotations

from pydantic import Field

from ._base import _Base, _Request
from .common import Page


class Key(_Base):
    """An API Key. Canonical required fields are nullable."""

    sid: str | None
    friendly_name: str | None
    date_created: str | None
    date_updated: str | None


class NewKey(Key):
    """A newly-created Key; ``secret`` is returned only by this response."""

    secret: str | None = Field(repr=False)


class KeyList(Page[Key]):
    keys: list[Key]
    page: int
    page_size: int


class CreateKeyRequest(_Request):
    """Body for ``POST /Keys``."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")


class UpdateKeyRequest(_Request):
    """Body for ``POST /Keys/{Sid}``."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")
