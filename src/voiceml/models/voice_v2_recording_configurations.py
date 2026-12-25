"""Voice /v2 Recording Configurations models (/v2/Configurations/Recording, #821).

Response models are tolerant ``_Base`` shapes; request ``configuration`` inputs are
strict ``_Request`` models rendered with ``by_alias=True`` camelCase keys and
``exclude_none=True`` (``configurationType`` defaults to ``"Recording"``).
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import Field

from ._base import _Base, _Request

# ---------------------------------------------------------------------------
# Request input models (inside configuration)
# ---------------------------------------------------------------------------


class VoiceV2RecordingCallbackInput(_Request):
    """A callback block (``url``, ``method``, ``events``) in a configuration input."""

    events: list[str] | None = None
    method: str | None = None
    url: str | None = None


class VoiceV2RecordingCompositionPolicyInput(_Request):
    """``compositionPolicy`` block in a configuration input."""

    channels: str | None = None
    track: str | None = None
    trim: str | None = None


class VoiceV2RecordingFeatureInput(_Request):
    """One ``features[]`` entry in a configuration input."""

    description: str | None = None
    feature_id: str | None = Field(default=None, alias="featureId")
    feature_type: str | None = Field(default=None, alias="type")


class VoiceV2RecordingMediaTransformationInput(_Request):
    """One ``mediaTransformations[]`` entry in a configuration input."""

    description: str | None = None
    media_transformation_id: str | None = Field(default=None, alias="mediaTransformationId")
    media_transformation_type: str | None = Field(default=None, alias="type")


class VoiceV2RecordingConfigurationInput(_Request):
    """The ``configuration`` object for create and update."""

    call_recording_status_callback: VoiceV2RecordingCallbackInput | None = Field(
        default=None, alias="callRecordingStatusCallback"
    )
    composition_policy: VoiceV2RecordingCompositionPolicyInput | None = Field(
        default=None, alias="compositionPolicy"
    )
    conference_recording_status_callback: VoiceV2RecordingCallbackInput | None = Field(
        default=None, alias="conferenceRecordingStatusCallback"
    )
    configuration_type: Literal["Recording"] = Field(default="Recording", alias="configurationType")
    features: list[VoiceV2RecordingFeatureInput] | None = None
    media_transformations: list[VoiceV2RecordingMediaTransformationInput] | None = Field(
        default=None, alias="mediaTransformations"
    )

    def to_wire(self) -> dict[str, Any]:
        """Render as the JSON ``configuration`` object (camelCase keys, ``None`` dropped)."""
        return self.model_dump(by_alias=True, mode="json", exclude_none=True)


# ---------------------------------------------------------------------------
# Response models
# ---------------------------------------------------------------------------


class VoiceV2RecordingCallback(_Base):
    """Response callback block; unset fields are ``None``."""

    events: list[str] | None = None
    method: str | None = None
    url: str | None = None


class VoiceV2RecordingCompositionPolicy(_Base):
    """Response ``compositionPolicy`` block."""

    channels: str | None = None
    track: str | None = None
    trim: str | None = None


class VoiceV2RecordingFeature(_Base):
    """Response ``features[]`` item including its type."""

    description: str | None = None
    feature_id: str | None = Field(default=None, alias="featureId")
    type: str | None = None


class VoiceV2RecordingMediaTransformation(_Base):
    """Response ``mediaTransformations[]`` item."""

    description: str | None = None
    media_transformation_id: str | None = Field(default=None, alias="mediaTransformationId")
    type: str | None = None


class VoiceV2RecordingConfigurationObject(_Base):
    """Response ``configuration`` object (every known key echoed, null when unset)."""

    call_recording_status_callback: VoiceV2RecordingCallback | None = Field(
        default=None, alias="callRecordingStatusCallback"
    )
    composition_policy: VoiceV2RecordingCompositionPolicy | None = Field(
        default=None, alias="compositionPolicy"
    )
    conference_recording_status_callback: VoiceV2RecordingCallback | None = Field(
        default=None, alias="conferenceRecordingStatusCallback"
    )
    configuration_type: str | None = Field(default=None, alias="configurationType")
    features: list[VoiceV2RecordingFeature] | None = None
    media_transformations: list[VoiceV2RecordingMediaTransformation] | None = Field(
        default=None, alias="mediaTransformations"
    )


class VoiceV2RecordingConfiguration(_Base):
    """A Voice v2 Recording Configuration resource (``voice_recordingconfiguration_…``)."""

    account_sid: str | None = None
    configuration: VoiceV2RecordingConfigurationObject | None = None
    date_created: str | None = None
    date_updated: str | None = None
    description: str | None = None
    id: str | None = None
    unique_name: str | None = None


class VoiceV2RecordingConfigurationListMeta(_Base):
    """``meta`` envelope of a Recording Configurations page."""

    direct_token: bool | None = None
    list_key: str | None = None
    next_token: str | None = None
    page_size: int | None = None
    previous_token: str | None = None


class VoiceV2RecordingConfigurationList(_Base):
    """One ``{content, meta}`` page of Recording Configurations."""

    content: list[VoiceV2RecordingConfiguration] | None = None
    meta: VoiceV2RecordingConfigurationListMeta | None = None
