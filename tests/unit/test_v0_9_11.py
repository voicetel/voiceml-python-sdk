"""OpenAPI 0.9.11 request model changes."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from voiceml.models import (
    CreateMessageFeedbackRequest,
    CreateParticipantRequest,
    UpdateCallRequest,
)


def test_update_call_time_limit_serialises() -> None:
    assert UpdateCallRequest(time_limit=90).to_form() == {"TimeLimit": 90}
    assert UpdateCallRequest(time_limit=-1).to_form() == {"TimeLimit": -1}


def test_participant_byoc_serialises() -> None:
    form = CreateParticipantRequest(
        from_="+14155550101",
        to="+14155550100",
        byoc="BY0123456789abcdef0123456789abcdef",
    ).to_form()
    assert form == {
        "From": "+14155550101",
        "To": "+14155550100",
        "Byoc": "BY0123456789abcdef0123456789abcdef",
    }


def test_message_feedback_outcome_is_required_and_validated() -> None:
    assert CreateMessageFeedbackRequest(outcome="confirmed").to_form() == {"Outcome": "confirmed"}
    with pytest.raises(ValidationError):
        CreateMessageFeedbackRequest()
    with pytest.raises(ValidationError):
        CreateMessageFeedbackRequest(outcome="maybe")
