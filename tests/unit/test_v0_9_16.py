"""Focused coverage for the OpenAPI 0.9.14–0.9.16 Conversations changes."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import parse_qs

import pytest
from pytest_httpx import HTTPXMock

from voiceml import AsyncClient, Client
from voiceml.models import (
    ConversationsV1ConfigAddressList,
    ConversationsV1ConversationMessageChannelMetadata,
    ConversationsV1ConversationMessageReceipt,
    ConversationsV1ServiceConversationMessageReceipt,
)

ACCOUNT_SID = "AC" + "f" * 32
API_KEY = "secret-key-1234"
BASE = "https://conversations.voicetel.com"
CH_SID = "CH" + "0" * 32
IM_SID = "IM" + "1" * 32
IS_SID = "IS" + "2" * 32
US_SID = "US" + "3" * 32
WH_SID = "WH" + "4" * 32

SPEC_PATH = Path(__file__).resolve().parent.parent / "fixtures" / "voiceml-openapi.json"


def _channel_metadata() -> dict[str, object]:
    return {
        "conversation_sid": CH_SID,
        "message_sid": IM_SID,
        "type": None,
        "data": None,
        "url": f"{BASE}/v1/Conversations/{CH_SID}/Messages/{IM_SID}/ChannelMetadata",
        "future_field": {"preserved": True},
    }


def _user_conversation() -> dict[str, object]:
    return {
        "account_sid": ACCOUNT_SID,
        "chat_service_sid": IS_SID,
        "conversation_sid": CH_SID,
        "user_sid": US_SID,
        "conversation_state": "active",
        "notification_level": "default",
        "date_created": "2026-12-22T00:00:00Z",
        "date_updated": "2026-12-22T00:00:00Z",
        "url": (f"{BASE}/v1/Services/{IS_SID}/Users/{US_SID}/Conversations/{CH_SID}"),
    }


def _form(httpx_mock: HTTPXMock, index: int) -> dict[str, list[str]]:
    request = httpx_mock.get_requests()[index]
    return parse_qs(request.content.decode(), keep_blank_values=True)


def test_channel_metadata_fetch_account_and_service(httpx_mock: HTTPXMock) -> None:
    account_url = f"{BASE}/v1/Conversations/{CH_SID}/Messages/{IM_SID}/ChannelMetadata"
    service_url = (
        f"{BASE}/v1/Services/{IS_SID}/Conversations/{CH_SID}/Messages/{IM_SID}/ChannelMetadata"
    )
    httpx_mock.add_response(method="GET", url=account_url, json=_channel_metadata())
    httpx_mock.add_response(method="GET", url=service_url, json=_channel_metadata())

    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        account = c.conversations_v1.conversations(CH_SID).messages.channel_metadata(IM_SID).fetch()
        service = (
            c.conversations_v1.services(IS_SID)
            .conversations(CH_SID)
            .messages.channel_metadata(IM_SID)
            .fetch()
        )

    assert isinstance(account, ConversationsV1ConversationMessageChannelMetadata)
    assert account.type is None
    assert account.data is None
    assert account.model_extra == {"future_field": {"preserved": True}}
    assert service.message_sid == IM_SID


async def test_channel_metadata_fetch_account_and_service_async(
    httpx_mock: HTTPXMock,
) -> None:
    account_url = f"{BASE}/v1/Conversations/{CH_SID}/Messages/{IM_SID}/ChannelMetadata"
    service_url = (
        f"{BASE}/v1/Services/{IS_SID}/Conversations/{CH_SID}/Messages/{IM_SID}/ChannelMetadata"
    )
    httpx_mock.add_response(method="GET", url=account_url, json=_channel_metadata())
    httpx_mock.add_response(method="GET", url=service_url, json=_channel_metadata())

    async with AsyncClient(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        account = (
            await c.conversations_v1.conversations(CH_SID).messages.channel_metadata(IM_SID).fetch()
        )
        service = (
            await c.conversations_v1.services(IS_SID)
            .conversations(CH_SID)
            .messages.channel_metadata(IM_SID)
            .fetch()
        )

    assert account.conversation_sid == CH_SID
    assert service.conversation_sid == CH_SID


def test_service_user_conversation_fetch_update_delete(httpx_mock: HTTPXMock) -> None:
    url = f"{BASE}/v1/Services/{IS_SID}/Users/{US_SID}/Conversations/{CH_SID}"
    httpx_mock.add_response(method="GET", url=url, json=_user_conversation())
    httpx_mock.add_response(method="POST", url=url, json=_user_conversation())
    httpx_mock.add_response(method="DELETE", url=url, status_code=204)

    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        conversations = c.conversations_v1.services(IS_SID).users(US_SID).conversations
        fetched = conversations.fetch(CH_SID)
        updated = conversations.update(
            CH_SID,
            notification_level="muted",
            last_read_message_index=42,
            last_read_timestamp="2026-12-22T01:02:03Z",
        )
        conversations.delete(CH_SID)

    assert fetched.conversation_sid == CH_SID
    assert updated.user_sid == US_SID
    assert _form(httpx_mock, 1) == {
        "NotificationLevel": ["muted"],
        "LastReadMessageIndex": ["42"],
        "LastReadTimestamp": ["2026-12-22T01:02:03Z"],
    }
    assert httpx_mock.get_requests()[2].method == "DELETE"


async def test_service_user_conversation_fetch_update_delete_async(
    httpx_mock: HTTPXMock,
) -> None:
    url = f"{BASE}/v1/Services/{IS_SID}/Users/{US_SID}/Conversations/{CH_SID}"
    httpx_mock.add_response(method="GET", url=url, json=_user_conversation())
    httpx_mock.add_response(method="POST", url=url, json=_user_conversation())
    httpx_mock.add_response(method="DELETE", url=url, status_code=204)

    async with AsyncClient(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        conversations = c.conversations_v1.services(IS_SID).users(US_SID).conversations
        await conversations.fetch(CH_SID)
        await conversations.update(CH_SID, notification_level="default")
        await conversations.delete(CH_SID)

    assert _form(httpx_mock, 1) == {"NotificationLevel": ["default"]}


@pytest.mark.parametrize("service_scoped", [False, True])
def test_scoped_webhook_configuration_fields(httpx_mock: HTTPXMock, service_scoped: bool) -> None:
    prefix = f"/v1/Services/{IS_SID}" if service_scoped else "/v1"
    collection_url = f"{BASE}{prefix}/Conversations/{CH_SID}/Webhooks"
    instance_url = f"{collection_url}/{WH_SID}"
    response = {"sid": WH_SID, "conversation_sid": CH_SID}
    httpx_mock.add_response(method="POST", url=collection_url, json=response, status_code=201)
    httpx_mock.add_response(method="POST", url=instance_url, json=response)

    with Client(account_sid=ACCOUNT_SID, api_key=API_KEY) as c:
        if service_scoped:
            webhooks = c.conversations_v1.services(IS_SID).conversations(CH_SID).webhooks
        else:
            webhooks = c.conversations_v1.conversations(CH_SID).webhooks
        webhooks.create(
            target="webhook",
            configuration_url="https://example.com/events",
            configuration_method="POST",
            configuration_flow_sid="FW" + "5" * 32,
            configuration_filters=["onMessageAdded", "onMessageUpdated"],
            configuration_triggers=["hello", "help"],
            configuration_replay_after=30,
        )
        webhooks.update(
            WH_SID,
            configuration_url="https://example.com/updated",
            configuration_method="GET",
            configuration_flow_sid="FW" + "6" * 32,
            configuration_filters=["onMessageRemoved"],
            configuration_triggers=["goodbye"],
            configuration_replay_after=60,
        )

    assert _form(httpx_mock, 0) == {
        "Target": ["webhook"],
        "Configuration.Url": ["https://example.com/events"],
        "Configuration.Method": ["POST"],
        "Configuration.FlowSid": ["FW" + "5" * 32],
        "Configuration.Filters": ["onMessageAdded", "onMessageUpdated"],
        "Configuration.Triggers": ["hello", "help"],
        "Configuration.ReplayAfter": ["30"],
    }
    assert _form(httpx_mock, 1) == {
        "Configuration.Url": ["https://example.com/updated"],
        "Configuration.Method": ["GET"],
        "Configuration.FlowSid": ["FW" + "6" * 32],
        "Configuration.Filters": ["onMessageRemoved"],
        "Configuration.Triggers": ["goodbye"],
        "Configuration.ReplayAfter": ["60"],
    }


def test_receipt_status_nullable_and_open() -> None:
    account = ConversationsV1ConversationMessageReceipt.model_validate(
        {"status": None, "future_field": 1}
    )
    service = ConversationsV1ServiceConversationMessageReceipt.model_validate(
        {"status": None, "future_field": 2}
    )
    assert account.status is None
    assert service.status is None
    assert account.model_extra == {"future_field": 1}
    assert service.model_extra == {"future_field": 2}
    assert ConversationsV1ConversationMessageReceipt(status="future").status == "future"


def test_config_address_list_uses_address_configurations() -> None:
    page = ConversationsV1ConfigAddressList.model_validate(
        {
            "address_configurations": [{"sid": "IG" + "7" * 32}],
            "meta": {},
            "future_field": True,
        }
    )
    assert page.address_configurations[0].sid == "IG" + "7" * 32
    assert page.items == page.address_configurations
    assert page.model_extra == {"future_field": True}

    spec = json.loads(SPEC_PATH.read_text())
    schema = spec["components"]["schemas"]["ConversationsV1ConfigAddressList"]
    assert "address_configurations" in schema["required"]
    assert "addresses" not in schema["properties"]


def test_provisioning_code_example_pattern_and_length() -> None:
    spec = json.loads(SPEC_PATH.read_text())
    code = spec["components"]["schemas"]["SipProvisionCode"]["properties"]["code"]
    assert code["example"] == "AB23-CDEF"
    assert code["minLength"] == code["maxLength"] == 9
    assert re.fullmatch(code["pattern"], code["example"])
    assert not re.fullmatch(code["pattern"], "AB12-CD34")
    assert spec["info"]["contact"]["url"] == "https://voiceml.voicetel.com"
    assert spec["servers"][0]["url"] == "https://voiceml.voicetel.com"
    assert "__VOICEML_BASE_URL__" not in json.dumps(spec)
