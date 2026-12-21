"""Exact wire format and host routing for the operations added in this release."""

from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

import pytest

from ..contract import _harness as H

A = f"/2010-04-01/Accounts/{H.ACCOUNT_SID}"
DEFAULT = H.DEFAULT_HOST
MESSAGING = H.MESSAGING_HOST


def _usage_window(name: str) -> Callable[[Any], Any]:
    def call(client: Any) -> Any:
        return getattr(client.usage_records, f"list_{name}")(page_size=1)

    return call


# (id, call, method, host, raw path, raw query, raw body)
CASES: list[tuple[str, Callable[[Any], Any], str, str, str, bytes, bytes]] = [
    ("accounts.fetch", lambda c: c.accounts.fetch(), "GET", DEFAULT, f"{A}.json", b"", b""),
    (
        "accounts.update",
        lambda c: c.accounts.update(friendly_name="Ops", voice_method="POST"),
        "POST",
        DEFAULT,
        f"{A}.json",
        b"",
        b"FriendlyName=Ops&VoiceMethod=POST",
    ),
    ("balance.fetch", lambda c: c.balance.fetch(), "GET", DEFAULT, f"{A}/Balance.json", b"", b""),
    (
        "outgoing_caller_ids.list",
        lambda c: c.outgoing_caller_ids.list(phone_number="+14155550100", page_size=5),
        "GET",
        DEFAULT,
        f"{A}/OutgoingCallerIds.json",
        b"PhoneNumber=%2B14155550100&PageSize=5",
        b"",
    ),
    (
        "outgoing_caller_ids.create",
        lambda c: c.outgoing_caller_ids.create(phone_number="+14155550100", friendly_name="Desk"),
        "POST",
        DEFAULT,
        f"{A}/OutgoingCallerIds.json",
        b"",
        b"PhoneNumber=%2B14155550100&FriendlyName=Desk",
    ),
    (
        "outgoing_caller_ids.fetch",
        lambda c: c.outgoing_caller_ids.get("PN1"),
        "GET",
        DEFAULT,
        f"{A}/OutgoingCallerIds/PN1.json",
        b"",
        b"",
    ),
    (
        "outgoing_caller_ids.update",
        lambda c: c.outgoing_caller_ids.update("PN1", friendly_name="Desk 2"),
        "POST",
        DEFAULT,
        f"{A}/OutgoingCallerIds/PN1.json",
        b"",
        b"FriendlyName=Desk+2",
    ),
    (
        "outgoing_caller_ids.delete",
        lambda c: c.outgoing_caller_ids.delete("PN1"),
        "DELETE",
        DEFAULT,
        f"{A}/OutgoingCallerIds/PN1.json",
        b"",
        b"",
    ),
    (
        "media.list",
        lambda c: c.messages.list_media("SM1", date_created_gt="2026-07-01"),
        "GET",
        DEFAULT,
        f"{A}/Messages/SM1/Media.json",
        b"DateCreated%3E=2026-07-01",
        b"",
    ),
    (
        "media.fetch",
        lambda c: c.messages.get_media("SM1", "ME1"),
        "GET",
        DEFAULT,
        f"{A}/Messages/SM1/Media/ME1.json",
        b"",
        b"",
    ),
    (
        "media.delete",
        lambda c: c.messages.delete_media("SM1", "ME1"),
        "DELETE",
        DEFAULT,
        f"{A}/Messages/SM1/Media/ME1.json",
        b"",
        b"",
    ),
    ("exports.list", lambda c: c.exports.list(), "GET", DEFAULT, f"{A}/Exports.json", b"", b""),
    (
        "exports.download",
        lambda c: c.exports.download("2026-07-01"),
        "GET",
        DEFAULT,
        f"{A}/Exports/2026-07-01",
        b"",
        b"",
    ),
    (
        "transcriptions.listAccount",
        lambda c: c.transcriptions.list(page_size=10),
        "GET",
        DEFAULT,
        f"{A}/Transcriptions.json",
        b"PageSize=10",
        b"",
    ),
    (
        "transcription.fetch",
        lambda c: c.transcriptions.get("TR1"),
        "GET",
        DEFAULT,
        f"{A}/Transcriptions/TR1.json",
        b"",
        b"",
    ),
    (
        "transcription.delete",
        lambda c: c.transcriptions.delete("TR1"),
        "DELETE",
        DEFAULT,
        f"{A}/Transcriptions/TR1.json",
        b"",
        b"",
    ),
    (
        "recording.transcriptions.list",
        lambda c: c.recordings.list_transcriptions("RE1"),
        "GET",
        DEFAULT,
        f"{A}/Recordings/RE1/Transcriptions.json",
        b"",
        b"",
    ),
    (
        "recording.transcription.fetch",
        lambda c: c.recordings.get_transcription("RE1", "TR1"),
        "GET",
        DEFAULT,
        f"{A}/Recordings/RE1/Transcriptions/TR1.json",
        b"",
        b"",
    ),
    (
        "recording.transcription.delete",
        lambda c: c.recordings.delete_transcription("RE1", "TR1"),
        "DELETE",
        DEFAULT,
        f"{A}/Recordings/RE1/Transcriptions/TR1.json",
        b"",
        b"",
    ),
    (
        "conferenceRecordings.create",
        lambda c: c.conferences.start_recording("CF1"),
        "POST",
        DEFAULT,
        f"{A}/Conferences/CF1/Recordings.json",
        b"",
        b"",
    ),
    (
        "openapi.yaml",
        lambda c: c.diagnostics.openapi_yaml(),
        "GET",
        DEFAULT,
        "/openapi.yaml",
        b"",
        b"",
    ),
    (
        "openapi.yml",
        lambda c: c.diagnostics.openapi_yml(),
        "GET",
        DEFAULT,
        "/openapi.yml",
        b"",
        b"",
    ),
    (
        "usageRecords.list",
        lambda c: c.usage_records.list(category="calls", start_date=date(2026, 7, 1)),
        "GET",
        DEFAULT,
        f"{A}/Usage/Records.json",
        b"Category=calls&StartDate=2026-07-01",
        b"",
    ),
    *[
        (
            f"usageRecords.list{wire}",
            _usage_window(name),
            "GET",
            DEFAULT,
            f"{A}/Usage/Records/{wire}.json",
            b"PageSize=1",
            b"",
        )
        for name, wire in [
            ("all_time", "AllTime"),
            ("daily", "Daily"),
            ("last_month", "LastMonth"),
            ("monthly", "Monthly"),
            ("this_month", "ThisMonth"),
            ("today", "Today"),
            ("yearly", "Yearly"),
            ("yesterday", "Yesterday"),
        ]
    ],
    (
        "sip_registrations.list",
        lambda c: c.sip.registrations.list(page_size=20),
        "GET",
        DEFAULT,
        f"{A}/SIP/Registrations.json",
        b"PageSize=20",
        b"",
    ),
    (
        "messaging.v1.services.phoneNumbers.list",
        lambda c: c.messaging_v1.services.phone_numbers("MG1").list(page_size=5),
        "GET",
        MESSAGING,
        "/v1/Services/MG1/PhoneNumbers",
        b"PageSize=5",
        b"",
    ),
    (
        "messaging.v1.services.phoneNumbers.create",
        lambda c: c.messaging_v1.services.phone_numbers("MG1").create(phone_number_sid="PN1"),
        "POST",
        MESSAGING,
        "/v1/Services/MG1/PhoneNumbers",
        b"",
        b"PhoneNumberSid=PN1",
    ),
    (
        "messaging.v1.services.phoneNumbers.fetch",
        lambda c: c.messaging_v1.services.phone_numbers("MG1").fetch("PN1"),
        "GET",
        MESSAGING,
        "/v1/Services/MG1/PhoneNumbers/PN1",
        b"",
        b"",
    ),
    (
        "messaging.v1.services.phoneNumbers.delete",
        lambda c: c.messaging_v1.services.phone_numbers("MG1").delete("PN1"),
        "DELETE",
        MESSAGING,
        "/v1/Services/MG1/PhoneNumbers/PN1",
        b"",
        b"",
    ),
    (
        "keys.list",
        lambda c: c.keys.list(page=2, page_size=5, page_token="tok"),
        "GET",
        DEFAULT,
        f"{A}/Keys.json",
        b"Page=2&PageSize=5&PageToken=tok",
        b"",
    ),
    (
        "keys.create",
        lambda c: c.keys.create(friendly_name="Desk", idempotency_key="key-1"),
        "POST",
        DEFAULT,
        f"{A}/Keys.json",
        b"",
        b"FriendlyName=Desk",
    ),
    (
        "keys.fetch",
        lambda c: c.keys.fetch("SK1"),
        "GET",
        DEFAULT,
        f"{A}/Keys/SK1.json",
        b"",
        b"",
    ),
    (
        "keys.update",
        lambda c: c.keys.update("SK1", friendly_name="New Name", idempotency_key="key-2"),
        "POST",
        DEFAULT,
        f"{A}/Keys/SK1.json",
        b"",
        b"FriendlyName=New+Name",
    ),
    (
        "keys.delete",
        lambda c: c.keys.delete("SK1"),
        "DELETE",
        DEFAULT,
        f"{A}/Keys/SK1.json",
        b"",
        b"",
    ),
    (
        "sip_domain_recording.fetch",
        lambda c: c.sip.domains.recording("SD1").fetch(),
        "GET",
        DEFAULT,
        f"{A}/SIP/Domains/SD1/Recording.json",
        b"",
        b"",
    ),
    (
        "sip_domain_recording.update",
        lambda c: c.sip.domains.recording("SD1").update(
            mode="record-from-answer", trim="do-not-trim"
        ),
        "POST",
        DEFAULT,
        f"{A}/SIP/Domains/SD1/Recording.json",
        b"",
        b"Mode=record-from-answer&Trim=do-not-trim",
    ),
    (
        "userDefinedMessageSubscriptions.create",
        lambda c: c.calls.create_user_defined_message_subscription(
            "CA1",
            callback="https://example.com/hook",
            method="POST",
            idempotency_key="form-1",
            idempotency_header="header-1",
        ),
        "POST",
        DEFAULT,
        f"{A}/Calls/CA1/UserDefinedMessageSubscriptions.json",
        b"",
        b"Callback=https%3A%2F%2Fexample.com%2Fhook&Method=POST&IdempotencyKey=form-1",
    ),
    (
        "userDefinedMessageSubscriptions.delete",
        lambda c: c.calls.delete_user_defined_message_subscription("CA1", "ZY1"),
        "DELETE",
        DEFAULT,
        f"{A}/Calls/CA1/UserDefinedMessageSubscriptions/ZY1.json",
        b"",
        b"",
    ),
    (
        "voice.v1.exportDays.list",
        lambda c: c.voice_v1.export_days.list(),
        "GET",
        DEFAULT,
        "/v1/Exports/Calls/Days",
        b"",
        b"",
    ),
    (
        "voice.v1.exportDays.fetch",
        lambda c: c.voice_v1.export_days.fetch("2026-07-01"),
        "GET",
        DEFAULT,
        "/v1/Exports/Calls/Days/2026-07-01",
        b"",
        b"",
    ),
    (
        "voice.v1.archives.delete",
        lambda c: c.voice_v1.archived_calls.delete("2026-07-01", "CA" + "0" * 32),
        "DELETE",
        DEFAULT,
        "/v1/Archives/2026-07-01/Calls/CA" + "0" * 32,
        b"",
        b"",
    ),
    (
        "voice.v1.dialingPermissions.bulkCountryUpdates.create",
        lambda c: c.voice_v1.dialing_permissions.bulk_country_updates.create(update_request="[]"),
        "POST",
        DEFAULT,
        "/v1/DialingPermissions/BulkCountryUpdates",
        b"",
        b"UpdateRequest=%5B%5D",
    ),
    (
        "voice.v1.dialingPermissions.countries.list",
        lambda c: c.voice_v1.dialing_permissions.countries.list(iso_code="US", page_size=5),
        "GET",
        DEFAULT,
        "/v1/DialingPermissions/Countries",
        b"IsoCode=US&PageSize=5",
        b"",
    ),
    (
        "voice.v1.dialingPermissions.countries.fetch",
        lambda c: c.voice_v1.dialing_permissions.countries.fetch("US"),
        "GET",
        DEFAULT,
        "/v1/DialingPermissions/Countries/US",
        b"",
        b"",
    ),
    (
        "voice.v1.dialingPermissions.countries.highRiskSpecialPrefixes.list",
        lambda c: c.voice_v1.dialing_permissions.countries.high_risk_special_prefixes("US").list(
            page=2
        ),
        "GET",
        DEFAULT,
        "/v1/DialingPermissions/Countries/US/HighRiskSpecialPrefixes",
        b"Page=2",
        b"",
    ),
]


@pytest.mark.parametrize(
    ("op_id", "call", "method", "host", "raw_path", "query", "body"),
    CASES,
    ids=[c[0] for c in CASES],
)
def test_new_operation_wire_format(
    op_id: str,
    call: Callable[[Any], Any],
    method: str,
    host: str,
    raw_path: str,
    query: bytes,
    body: bytes,
) -> None:
    recorder = H.Recorder()
    client, _ = H.make_clients(recorder)
    call(client)
    assert len(recorder.requests) == 1
    sent = recorder.requests[0]
    assert sent.method == method
    assert sent.url.host == host
    assert sent.url.raw_path.split(b"?")[0] == raw_path.encode()
    assert sent.url.query == query
    assert sent.content == body
    op = H.match_op(method, raw_path)
    assert op is not None and op.op_id == op_id
    assert ("authorization" in sent.headers) is op.auth


def test_idempotency_header_is_not_a_form_field() -> None:
    recorder = H.Recorder()
    client, _ = H.make_clients(recorder)
    client.keys.create(idempotency_key="header-1")
    sent = recorder.requests[0]
    assert sent.headers["Idempotency-Key"] == "header-1"
    assert b"Idempotency" not in sent.content

    recorder.requests.clear()
    client.calls.create_user_defined_message_subscription(
        "CA1",
        callback="https://example.com/hook",
        idempotency_key="form-1",
        idempotency_header="header-2",
    )
    sent = recorder.requests[0]
    assert sent.headers["Idempotency-Key"] == "header-2"
    assert b"IdempotencyKey=form-1" in sent.content
    assert b"header-2" not in sent.content


def test_key_idempotency_header_rejects_empty_value() -> None:
    recorder = H.Recorder()
    client, _ = H.make_clients(recorder)
    with pytest.raises(ValueError, match="idempotency_key must not be empty"):
        client.keys.create(idempotency_key="")
    assert recorder.requests == []


def test_shared_idempotency_header_rejects_empty_value() -> None:
    recorder = H.Recorder()
    client, _ = H.make_clients(recorder)
    with pytest.raises(ValueError, match="Idempotency-Key must not be empty"):
        client.messages.create_feedback("SM1", outcome="confirmed", idempotency_key="")
    assert recorder.requests == []


def test_subscription_idempotency_header_rejects_empty_value_in_both_surfaces() -> None:
    recorder = H.Recorder()
    client, aclient = H.make_clients(recorder)
    calls: list[Callable[[], Any]] = [
        lambda: client.calls.create_user_defined_message_subscription(
            "CA1", callback="https://example.com/hook", idempotency_header=""
        ),
        lambda: aclient.calls.create_user_defined_message_subscription(
            "CA1", callback="https://example.com/hook", idempotency_header=""
        ),
    ]
    for call in calls:
        recorder.requests.clear()
        with pytest.raises(ValueError, match="Idempotency-Key must not be empty"):
            H._drive(call, [], {})
        assert recorder.requests == []


def test_keys_required_empty_form_body_has_form_content_type() -> None:
    recorder = H.Recorder()
    client, _ = H.make_clients(recorder)
    for call in (lambda: client.keys.create(), lambda: client.keys.update("SK1")):
        recorder.requests.clear()
        call()
        sent = recorder.requests[0]
        assert sent.content == b""
        assert sent.headers["Content-Type"] == "application/x-www-form-urlencoded"
        observed, problems = H.check_request(sent)
        assert problems == []
        assert observed is not None and observed.op.body_required


def test_sip_domain_recording_requires_mode_or_trim() -> None:
    recorder = H.Recorder()
    client, _ = H.make_clients(recorder)
    with pytest.raises(ValueError, match="Mode or Trim is required"):
        client.sip.domains.recording("SD1").update()
    assert recorder.requests == []


def test_all_52_added_operations_are_listed() -> None:
    assert len(CASES) == 52
    assert len({c[0] for c in CASES}) == 52
