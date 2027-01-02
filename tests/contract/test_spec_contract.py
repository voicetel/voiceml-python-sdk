"""Spec-driven contract test.

Every public method reachable from ``Client`` and ``AsyncClient`` is called through a
mocked transport (once with only required arguments, once with every argument) and
each recorded request is matched against the vendored OpenAPI document:

* ``(method, path template incl. .json)`` matches exactly one operationId;
* query / form / JSON keys are a subset of the operation's declared parameters and
  properties, and the required ones are present;
* the host is the product host for the operation's tag;
* ``Authorization`` is present exactly when the operation's ``security`` requires it.

It also asserts that every SDK-reachable operation in the spec is covered
(364/364); the two diagnostic provider reads are explicitly not exposed.
"""

from __future__ import annotations

from functools import cache
from typing import Literal

import pytest

from . import _harness as H

# Operations that cannot be expressed through the SDK. Every entry must document
# why it remains unexposed.
UNCOVERABLE_OPS: dict[str, str] = {
    "meetingProvider.fetch": (
        "Server-to-server diagnostic read; not exposed by this source-only fan-out."
    ),
    "rtcTurnProvider.fetch": (
        "Server-to-server diagnostic read; not exposed by this source-only fan-out."
    ),
}

# Spec parameters the SDK deliberately does not expose. DomainName arrived in
# the canonical 0.9.23 update schema; this source-only fan-out leaves the request
# model unchanged.
UNEXPOSED_PARAMS: dict[str, set[str]] = {"sip_domains.update": {"DomainName"}}

Which = Literal["sync", "async"]


@cache
def report(which: Which) -> H.Report:
    return H.exercise(which)


def test_spec_fixture_is_the_full_public_spec() -> None:
    assert H.load_spec()["info"]["version"] == "0.9.25"
    assert len(H.load_spec()["paths"]) == 207
    assert len(H.build_ops()) == 366
    assert sum("Idempotency-Key" in op.header_params for op in H.build_ops()) == 55


def test_webhook_method_is_nullable_in_canonical_0_9_25() -> None:
    method = H.load_spec()["components"]["schemas"]["ConversationsV1ServiceWebhookConfiguration"][
        "properties"
    ]["method"]
    assert method["type"] == ["string", "null"]
    assert method["enum"] == ["GET", "POST", None]


def test_balance_descriptions_are_canonical_0_9_24() -> None:
    operation = H.load_spec()["paths"]["/2010-04-01/Accounts/{AccountSid}/Balance.json"]["get"]
    properties = operation["responses"]["200"]["content"]["application/json"]["schema"][
        "properties"
    ]
    assert properties["balance"]["description"] == (
        "The balance of the Account, in units specified by the currency. Live from "
        "carrier billing when the billing bridge answers; otherwise the fallback "
        "stub value 0.00."
    )
    assert properties["currency"]["description"] == (
        "The units of currency for the account balance. Live from carrier billing "
        "when the billing bridge answers; otherwise the fallback stub value USD."
    )


@pytest.mark.parametrize("which", ["sync", "async"])
def test_every_spec_operation_is_reachable(which: Which) -> None:
    covered = set(report(which).covered)
    missing = sorted(
        f"{op.op_id} ({op.method} {op.path})"
        for op in H.build_ops()
        if op.op_id not in covered and op.op_id not in UNCOVERABLE_OPS
    )
    assert missing == [], f"{len(missing)} spec operations have no SDK method"
    assert len(covered) == 364


@pytest.mark.parametrize("which", ["sync", "async"])
def test_every_request_matches_the_spec(which: Which) -> None:
    issues = list(report(which).issues)
    assert issues == []


@pytest.mark.parametrize("which", ["sync", "async"])
def test_every_spec_parameter_is_sendable(which: Which) -> None:
    rep = report(which)
    gaps: dict[str, list[str]] = {}
    for op in H.build_ops():
        if op.op_id not in rep.covered:
            continue
        declared = set(op.query)
        for body in op.bodies[:1]:
            declared |= set(body.props)
        missing = (
            declared - rep.sent_keys.get(op.op_id, set()) - UNEXPOSED_PARAMS.get(op.op_id, set())
        )
        if missing:
            gaps[op.op_id] = sorted(missing)
    assert gaps == {}


@pytest.mark.parametrize("which", ["sync", "async"])
def test_every_spec_header_parameter_is_sendable(which: Which) -> None:
    rep = report(which)
    gaps: dict[str, list[str]] = {}
    for op in H.build_ops():
        if op.op_id not in rep.covered or not op.header_params:
            continue
        missing = set(op.header_params) - rep.sent_headers.get(op.op_id, set())
        if missing:
            gaps[op.op_id] = sorted(missing)
    assert gaps == {}


def test_sync_and_async_surfaces_match() -> None:
    sync_methods = set(report("sync").methods)
    async_methods = set(report("async").methods)
    assert sync_methods == async_methods


@pytest.mark.parametrize("which", ["sync", "async"])
def test_list_envelopes_know_their_product_host(which: Which) -> None:
    hosts = {
        "default": H.DEFAULT_HOST,
        "messaging": H.MESSAGING_HOST,
        "conversations": H.CONVERSATIONS_HOST,
    }
    wrong = [
        f"{label}: page product {product!r} but fetched from {host}"
        for label, product, host in report(which).list_products
        if hosts[product] != host
    ]
    assert wrong == []


def test_request_enums_are_constrained_to_the_spec() -> None:
    assert H.request_model_enum_issues() == []
