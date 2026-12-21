"""Conference + participant resources."""

from __future__ import annotations

from typing import Literal

from pydantic import Field

from ._base import _Base, _Request
from .calls import (
    CallStatusCallbackEvent,
    HttpMethod,
    MachineDetectionMode,
    RecordingChannelsLayout,
    RecordingTrack,
)
from .common import Page

ConferenceStatus = Literal["init", "in-progress", "completed"]
ParticipantStatus = Literal[
    "queued",
    "connecting",
    "ringing",
    "connected",
    "on-hold",
    "complete",
    "failed",
    "completed",
]


class Conference(_Base):
    sid: str | None = None
    account_sid: str | None = None
    friendly_name: str | None = None
    status: ConferenceStatus | str
    region: str | None = None
    api_version: str | None = None
    uri: str | None = None
    date_created: str | None = None
    date_updated: str | None = None
    reason_conference_ended: str | None = None
    call_sid_ending_conference: str | None = None
    subresource_uris: dict[str, str] | None = None
    member_count: int | None = None


class ConferenceList(Page[Conference]):
    conferences: list[Conference] = Field(default_factory=list)


class Participant(_Base):
    """A conference participant. ``api_version`` is deprecated (no longer emitted)."""

    call_sid: str | None = None
    conference_sid: str | None = None
    account_sid: str | None = None
    muted: bool | None = None
    hold: bool | None = None
    coaching: bool | None = None
    call_sid_to_coach: str | None = None
    queue_time: str | None = None
    start_conference_on_enter: bool | None = None
    end_conference_on_exit: bool | None = None
    status: ParticipantStatus | str
    label: str | None = None
    api_version: str | None = None
    uri: str | None = None
    date_created: str | None = None
    date_updated: str | None = None


class ParticipantList(Page[Participant]):
    participants: list[Participant] = Field(default_factory=list)


class EndConferenceRequest(_Request):
    """Conference update; ``Status=completed`` is optional when only announcing."""

    status: Literal["completed"] | None = Field(default=None, alias="Status")
    announce_url: str | None = Field(default=None, alias="AnnounceUrl")
    announce_method: HttpMethod | None = Field(default=None, alias="AnnounceMethod")


class UpdateParticipantRequest(_Request):
    """Participant update; only supplied fields are sent."""

    muted: bool | None = Field(default=None, alias="Muted")
    hold: bool | None = Field(default=None, alias="Hold")
    coaching: bool | None = Field(default=None, alias="Coaching")
    call_sid_to_coach: str | None = Field(default=None, alias="CallSidToCoach")
    announce_url: str | None = Field(default=None, alias="AnnounceUrl")
    announce_method: HttpMethod | None = Field(default=None, alias="AnnounceMethod")
    beep_on_exit: bool | None = Field(default=None, alias="BeepOnExit")
    end_conference_on_exit: bool | None = Field(default=None, alias="EndConferenceOnExit")
    hold_url: str | None = Field(default=None, alias="HoldUrl")
    hold_method: HttpMethod | None = Field(default=None, alias="HoldMethod")


class CreateParticipantRequest(_Request):
    """``POST /Conferences/{sid}/Participants`` — ``From`` and ``To`` are required."""

    from_: str = Field(alias="From")
    to: str = Field(alias="To")
    byoc: str | None = Field(default=None, alias="Byoc")
    call_sid_to_coach: str | None = Field(default=None, alias="CallSidToCoach")
    client_notification_url: str | None = Field(default=None, alias="ClientNotificationUrl")
    coaching: bool | None = Field(default=None, alias="Coaching")
    time_limit: int | None = Field(default=None, alias="TimeLimit")
    label: str | None = Field(default=None, alias="Label")
    muted: bool | None = Field(default=None, alias="Muted")
    start_conference_on_enter: bool | None = Field(default=None, alias="StartConferenceOnEnter")
    end_conference_on_exit: bool | None = Field(default=None, alias="EndConferenceOnExit")
    timeout: int | None = Field(default=None, alias="Timeout")
    status_callback: str | None = Field(default=None, alias="StatusCallback")
    status_callback_method: Literal["GET", "POST"] | None = Field(
        default=None, alias="StatusCallbackMethod"
    )
    status_callback_event: list[CallStatusCallbackEvent] | None = Field(
        default=None, alias="StatusCallbackEvent"
    )
    conference_status_callback: str | None = Field(default=None, alias="ConferenceStatusCallback")
    conference_status_callback_method: Literal["GET", "POST"] | None = Field(
        default=None, alias="ConferenceStatusCallbackMethod"
    )
    conference_status_callback_event: str | None = Field(
        default=None, alias="ConferenceStatusCallbackEvent"
    )
    amd_status_callback: str | None = Field(default=None, alias="AmdStatusCallback")
    amd_status_callback_method: HttpMethod | None = Field(
        default=None, alias="AmdStatusCallbackMethod"
    )
    beep: str | None = Field(default=None, alias="Beep")
    conference_record: str | None = Field(default=None, alias="ConferenceRecord")
    conference_recording_status_callback: str | None = Field(
        default=None, alias="ConferenceRecordingStatusCallback"
    )
    conference_recording_status_callback_event: list[str] | None = Field(
        default=None, alias="ConferenceRecordingStatusCallbackEvent"
    )
    conference_recording_status_callback_method: HttpMethod | None = Field(
        default=None, alias="ConferenceRecordingStatusCallbackMethod"
    )
    conference_trim: str | None = Field(default=None, alias="ConferenceTrim")
    machine_detection: MachineDetectionMode | None = Field(default=None, alias="MachineDetection")
    machine_detection_silence_timeout: int | None = Field(
        default=None, alias="MachineDetectionSilenceTimeout"
    )
    machine_detection_speech_end_threshold: int | None = Field(
        default=None, alias="MachineDetectionSpeechEndThreshold"
    )
    machine_detection_speech_threshold: int | None = Field(
        default=None, alias="MachineDetectionSpeechThreshold"
    )
    machine_detection_timeout: int | None = Field(default=None, alias="MachineDetectionTimeout")
    max_participants: int | None = Field(default=None, alias="MaxParticipants")
    record: bool | None = Field(default=None, alias="Record")
    recording_channels: RecordingChannelsLayout | None = Field(
        default=None, alias="RecordingChannels"
    )
    recording_status_callback: str | None = Field(default=None, alias="RecordingStatusCallback")
    recording_status_callback_method: HttpMethod | None = Field(
        default=None, alias="RecordingStatusCallbackMethod"
    )
    recording_track: RecordingTrack | None = Field(default=None, alias="RecordingTrack")
    trim: str | None = Field(default=None, alias="Trim")
    wait_method: HttpMethod | None = Field(default=None, alias="WaitMethod")
    wait_url: str | None = Field(default=None, alias="WaitUrl")
