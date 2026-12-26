"""Unit tests for the OpenAPI 0.9.22 SIP Domain MessageWaiting resource."""

from __future__ import annotations

from urllib.parse import parse_qs

import pytest
from pydantic import ValidationError
from pytest_httpx import HTTPXMock

from voiceml import AsyncClient, Client, NotFoundError
from voiceml.models import SipMessageWaiting, UpdateSipMessageWaitingRequest

ACCOUNT_SID = "AC" + "f" * 32
API_KEY = "secret-key-1234"
BASE = "https://voiceml.voicetel.com"
DOMAIN_SID = "SD" + "1" * 32
URL = (
    f"{BASE}/2010-04-01/Accounts/{ACCOUNT_SID}/SIP/Domains/{DOMAIN_SID}/MessageWaiting/alice.1.json"
)


def _payload(**overrides: object) -> dict:
    out = {
        "account_sid": ACCOUNT_SID,
        "domain_sid": DOMAIN_SID,
        "username": "alice.1",
        "new_messages": 3,
        "old_messages": 1,
        "messages_waiting": True,
        "date_updated": "Sat, 26 Dec 2026 12:00:00 +0000",
        "uri": (
            f"/2010-04-01/Accounts/{ACCOUNT_SID}/SIP/Domains/{DOMAIN_SID}"
            "/MessageWaiting/alice.1.json"
        ),
    }
    out.update(overrides)
    return out


def _form(content: bytes) -> dict[str, list[str]]:
    return parse_qs(content.decode(), keep_blank_values=True)


def test_sync_message_waiting_fetch_update_delete(httpx_mock: HTTPXMock):
    httpx_mock.add_response(method="GET", url=URL, json=_payload())
    httpx_mock.add_response(method="POST", url=URL, status_code=201, json=_payload())
    httpx_mock.add_response(method="POST", url=URL, json=_payload(new_messages=4))
    httpx_mock.add_response(method="DELETE", url=URL, status_code=204)
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        mw = c.sip.domains.message_waiting(DOMAIN_SID, "alice.1")
        got = mw.fetch()
        created = mw.update(new_messages=4, old_messages=2)
        updated = mw.update(old_messages=0)
        mw.delete()
    assert got.username == "alice.1" and got.new_messages == 3
    assert got.old_messages == 1 and got.messages_waiting is True
    assert created.new_messages == 3 and updated.new_messages == 4
    reqs = httpx_mock.get_requests()
    assert [r.method for r in reqs] == ["GET", "POST", "POST", "DELETE"]
    assert all(str(r.url) == URL for r in reqs)
    assert _form(reqs[1].content) == {"NewMessages": ["4"], "OldMessages": ["2"]}
    assert _form(reqs[2].content) == {"OldMessages": ["0"]}
    assert reqs[3].content == b""


async def test_async_message_waiting(httpx_mock: HTTPXMock):
    httpx_mock.add_response(method="GET", url=URL, json=_payload())
    httpx_mock.add_response(method="POST", url=URL, json=_payload())
    httpx_mock.add_response(method="DELETE", url=URL, status_code=204)
    async with AsyncClient(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        mw = c.sip.domains.message_waiting(DOMAIN_SID, "alice.1")
        got = await mw.fetch()
        updated = await mw.update(new_messages=0)
        await mw.delete()
    assert got.messages_waiting is True and updated.new_messages == 3
    reqs = httpx_mock.get_requests()
    assert [r.method for r in reqs] == ["GET", "POST", "DELETE"]
    assert _form(reqs[1].content) == {"NewMessages": ["0"]}


def test_message_waiting_not_found(httpx_mock: HTTPXMock):
    httpx_mock.add_response(
        method="GET",
        url=URL,
        status_code=404,
        json={"code": 20404, "message": "The requested resource was not found", "status": 404},
    )
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c, pytest.raises(NotFoundError):
        c.sip.domains.message_waiting(DOMAIN_SID, "alice.1").fetch()


def test_message_waiting_model_and_request_validation():
    mw = SipMessageWaiting.model_validate(_payload(messages_waiting=False))
    assert mw.messages_waiting is False and mw.old_messages == 1
    for kwargs in ({}, {"new_messages": -1}, {"old_messages": 100000}):
        with pytest.raises(ValidationError):
            UpdateSipMessageWaitingRequest(**kwargs)
    assert UpdateSipMessageWaitingRequest(new_messages=0).to_form() == {"NewMessages": 0}
    assert UpdateSipMessageWaitingRequest(old_messages=99999).to_form() == {"OldMessages": 99999}


def test_message_waiting_username_path_encoding(httpx_mock: HTTPXMock):
    encoded = (
        f"{BASE}/2010-04-01/Accounts/{ACCOUNT_SID}/SIP/Domains/{DOMAIN_SID}"
        "/MessageWaiting/alice%2B1.json"
    )
    httpx_mock.add_response(method="GET", url=encoded, json=_payload(username="alice+1"))
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        got = c.sip.domains.message_waiting(DOMAIN_SID, "alice+1").fetch()
    assert got.username == "alice+1"
    req = httpx_mock.get_request()
    assert (
        req is not None
        and req.url.raw_path
        == (
            f"/2010-04-01/Accounts/{ACCOUNT_SID}/SIP/Domains/{DOMAIN_SID}"
            "/MessageWaiting/alice%2B1.json"
        ).encode()
    )
