"""Unit tests for ``client.voice_v2_recording_configurations`` (sync and async)."""

from __future__ import annotations

import json
from urllib.parse import parse_qs

import pytest
from pytest_httpx import HTTPXMock

from voiceml import AsyncClient, Client, NotFoundError
from voiceml.models import (
    VoiceV2RecordingCallbackInput,
    VoiceV2RecordingCompositionPolicyInput,
    VoiceV2RecordingConfigurationInput,
)

ACCOUNT_SID = "AC" + "a" * 32
API_KEY = "api-key-test"
BASE = "https://voiceml.voicetel.com"
RC_URL = f"{BASE}/v2/Configurations/Recording"
CFG_ID = "voice_recordingconfiguration_01manqhpqnfa38k84en03gqd4b"


def _payload() -> dict:
    return {
        "account_sid": ACCOUNT_SID,
        "configuration": {
            "callRecordingStatusCallback": {
                "url": "https://example.com/cb",
                "method": "POST",
                "events": ["in-progress", "completed"],
            },
            "compositionPolicy": {"channels": "mono", "track": "inbound", "trim": "do-not-trim"},
            "conferenceRecordingStatusCallback": None,
            "configurationType": "Recording",
            "features": None,
            "mediaTransformations": None,
        },
        "date_created": "2026-12-25T04:32:00Z",
        "date_updated": "2026-12-25T04:32:00Z",
        "description": "main config",
        "id": CFG_ID,
        "unique_name": "my_cfg",
    }


def _cfg_input() -> VoiceV2RecordingConfigurationInput:
    return VoiceV2RecordingConfigurationInput(
        composition_policy=VoiceV2RecordingCompositionPolicyInput(
            channels="mono", trim="do-not-trim"
        ),
        call_recording_status_callback=VoiceV2RecordingCallbackInput(
            url="https://example.com/cb", method="POST", events=["completed"]
        ),
        conference_recording_status_callback=None,
    )


def test_sync_create_and_wire_body(httpx_mock: HTTPXMock):
    httpx_mock.add_response(method="POST", url=RC_URL, status_code=201, json=_payload())
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        out = c.voice_v2_recording_configurations.create(
            configuration=_cfg_input(), description="main config", unique_name="my_cfg"
        )
    assert out.id == CFG_ID
    assert out.configuration is not None
    assert out.configuration.composition_policy is not None
    assert out.configuration.composition_policy.channels == "mono"
    req = httpx_mock.get_request()
    assert req is not None and req.method == "POST"
    assert req.headers["content-type"].startswith("application/json")
    body = json.loads(req.content.decode())
    assert set(body.keys()) == {"configuration", "description", "unique_name"}
    assert body["unique_name"] == "my_cfg" and body["description"] == "main config"
    assert body["configuration"]["configurationType"] == "Recording"
    assert body["configuration"]["compositionPolicy"]["channels"] == "mono"
    assert body["configuration"]["callRecordingStatusCallback"]["events"] == ["completed"]


def test_sync_fetch_by_id_and_unique_name(httpx_mock: HTTPXMock):
    httpx_mock.add_response(method="GET", url=f"{RC_URL}/{CFG_ID}", json=_payload())
    httpx_mock.add_response(method="GET", url=f"{RC_URL}/my_cfg", json=_payload())
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        a = c.voice_v2_recording_configurations.fetch(CFG_ID)
        b = c.voice_v2_recording_configurations.fetch("my_cfg")
    assert a.id == CFG_ID and b.unique_name == "my_cfg"


def test_sync_list_queries_and_meta(httpx_mock: HTTPXMock):
    page = {
        "content": [_payload()],
        "meta": {
            "direct_token": True,
            "list_key": "content",
            "next_token": "next-tok",
            "page_size": 1,
            "previous_token": "",
        },
    }
    httpx_mock.add_response(method="GET", url=f"{RC_URL}?pageSize=1&pageToken=next-tok", json=page)
    httpx_mock.add_response(method="GET", url=RC_URL, json=page)
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        p1 = c.voice_v2_recording_configurations.list(page_size=1, page_token="next-tok")
        p0 = c.voice_v2_recording_configurations.list()
    assert p1.content and p1.content[0].id == CFG_ID
    assert p1.meta is not None and p1.meta.next_token == "next-tok"
    assert p1.meta.direct_token is True and p1.meta.page_size == 1
    assert p0.meta is not None
    reqs = [r for r in httpx_mock.get_requests()]
    qs = [
        parse_qs(r.url.query.decode()) for r in reqs if r.url.path == "/v2/Configurations/Recording"
    ]
    assert {"pageSize": ["1"], "pageToken": ["next-tok"]} in qs
    assert {} in qs


def test_sync_update_and_delete(httpx_mock: HTTPXMock):
    httpx_mock.add_response(method="PUT", url=f"{RC_URL}/{CFG_ID}", json=_payload())
    httpx_mock.add_response(method="DELETE", url=f"{RC_URL}/{CFG_ID}", status_code=204)
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        u = c.voice_v2_recording_configurations.update(CFG_ID, configuration=_cfg_input())
        c.voice_v2_recording_configurations.delete(CFG_ID)
    assert u.id == CFG_ID
    reqs = httpx_mock.get_requests()
    assert [r.method for r in reqs] == ["PUT", "DELETE"]
    assert json.loads(reqs[0].content.decode())["configuration"]["configurationType"] == "Recording"
    assert reqs[1].content == b""


def test_sync_api_error_propagates(httpx_mock: HTTPXMock):
    httpx_mock.add_response(
        method="GET",
        url=f"{RC_URL}/missing",
        status_code=404,
        json={
            "code": 46004,
            "message": "Recording: Configuration not found in account",
            "status": 404,
        },
    )
    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c, pytest.raises(NotFoundError):
        c.voice_v2_recording_configurations.fetch("missing")


async def test_async_crud_and_list(httpx_mock: HTTPXMock):
    page = {"content": [_payload()], "meta": {"page_size": 1, "next_token": ""}}
    httpx_mock.add_response(method="POST", url=RC_URL, status_code=201, json=_payload())
    httpx_mock.add_response(method="GET", url=f"{RC_URL}/{CFG_ID}", json=_payload())
    httpx_mock.add_response(method="GET", url=f"{RC_URL}?pageSize=2", json=page)
    httpx_mock.add_response(method="PUT", url=f"{RC_URL}/{CFG_ID}", json=_payload())
    httpx_mock.add_response(method="DELETE", url=f"{RC_URL}/{CFG_ID}", status_code=204)

    async with AsyncClient(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        cres = await c.voice_v2_recording_configurations.create(
            configuration=_cfg_input(), unique_name="my_cfg"
        )
        f = await c.voice_v2_recording_configurations.fetch(CFG_ID)
        lst = await c.voice_v2_recording_configurations.list(page_size=2)
        u = await c.voice_v2_recording_configurations.update(CFG_ID, configuration=_cfg_input())
        await c.voice_v2_recording_configurations.delete(CFG_ID)

    assert cres.id == CFG_ID and f.id == CFG_ID and u.id == CFG_ID
    assert lst.meta is not None and lst.meta.page_size == 1
