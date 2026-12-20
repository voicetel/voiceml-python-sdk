"""Open-string Usage categories on response models and sync/async queries."""

from __future__ import annotations

import inspect
from typing import get_type_hints

import pytest

from voiceml.models import UsageRecord
from voiceml.resources.usage import UsageRecordsAsyncResource, UsageRecordsResource

from ..contract import _harness as H

OPEN_CATEGORIES = ("calleridlookups", "sms-inbound-shortcode")


@pytest.mark.parametrize("category", OPEN_CATEGORIES)
def test_usage_record_accepts_open_category(category: str) -> None:
    assert UsageRecord.model_validate({"category": category}).category == category


def test_usage_record_category_is_nullable() -> None:
    assert UsageRecord.model_validate({"category": None}).category is None


@pytest.mark.parametrize("category", OPEN_CATEGORIES)
def test_usage_query_accepts_open_category_in_both_surfaces(category: str) -> None:
    recorder = H.Recorder()
    client, aclient = H.make_clients(recorder)
    calls = (
        lambda: client.usage_records.list(category=category),
        lambda: aclient.usage_records.list(category=category),
    )
    for call in calls:
        recorder.requests.clear()
        H._drive(call, [], {})
        assert len(recorder.requests) == 1
        assert recorder.requests[0].url.query == f"Category={category}".encode()


def test_public_usage_category_annotations_are_open_strings() -> None:
    checked = 0
    for resource in (UsageRecordsResource, UsageRecordsAsyncResource):
        for name in dir(resource):
            method = getattr(resource, name)
            if name.startswith("_") or not inspect.isfunction(method):
                continue
            hints = get_type_hints(method)
            if "category" in hints:
                assert hints["category"] == str | None, f"{resource.__name__}.{name}"
                checked += 1
    assert checked == 20
