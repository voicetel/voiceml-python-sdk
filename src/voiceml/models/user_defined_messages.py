"""User-defined messages and their call-leg subscriptions."""

from __future__ import annotations

from typing import Literal

from pydantic import Field

from ._base import _Base, _Request


class UserDefinedMessage(_Base):
    """A message accepted for delivery to a Voice SDK client."""

    sid: str | None = None
    account_sid: str | None = None
    call_sid: str | None = None
    date_created: str | None = None


class CreateUserDefinedMessageRequest(_Request):
    """Body for ``POST /Calls/{CallSid}/UserDefinedMessages``."""

    content: str = Field(alias="Content")
    idempotency_key: str | None = Field(default=None, alias="IdempotencyKey")


class UserDefinedMessageSubscription(_Base):
    """A callback subscription on a call leg; required fields are nullable."""

    sid: str | None
    account_sid: str | None
    call_sid: str | None
    date_created: str | None
    uri: str | None


class CreateUserDefinedMessageSubscriptionRequest(_Request):
    """Body for ``POST /Calls/{CallSid}/UserDefinedMessageSubscriptions``."""

    callback: str = Field(alias="Callback")
    method: Literal["GET", "POST"] | None = Field(default=None, alias="Method")
    idempotency_key: str | None = Field(default=None, alias="IdempotencyKey")
