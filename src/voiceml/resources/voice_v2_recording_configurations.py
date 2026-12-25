"""``/v2/Configurations/Recording`` — Voice v2 Recording Configurations (sync and async).

Exposed under ``client.voice_v2_recording_configurations.*`` on the default host.
Account-implicit (HTTP Basic auth); JSON bodies, no ``.json`` suffix.
"""

from __future__ import annotations

from typing import Any

from .._http import AsyncTransport, Transport
from ..models import (
    VoiceV2RecordingConfiguration,
    VoiceV2RecordingConfigurationInput,
    VoiceV2RecordingConfigurationList,
)
from ._base import path


def _body(
    configuration: VoiceV2RecordingConfigurationInput,
    description: str | None,
    unique_name: str | None,
) -> dict[str, Any]:
    out: dict[str, Any] = {"configuration": configuration.to_wire()}
    if description is not None:
        out["description"] = description
    if unique_name is not None:
        out["unique_name"] = unique_name
    return out


def _query(page_size: int | None, page_token: str | None) -> dict[str, Any] | None:
    q: dict[str, Any] = {}
    if page_size is not None:
        q["pageSize"] = page_size
    if page_token is not None:
        q["pageToken"] = page_token
    return q or None


class VoiceV2RecordingConfigurationsResource:
    """Operations on ``/v2/Configurations/Recording`` (sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def create(
        self,
        *,
        configuration: VoiceV2RecordingConfigurationInput,
        description: str | None = None,
        unique_name: str | None = None,
    ) -> VoiceV2RecordingConfiguration:
        """Create a Recording Configuration (POST -> 201)."""
        return VoiceV2RecordingConfiguration.model_validate(
            self._t.request(
                "POST",
                path("v2", "Configurations", "Recording"),
                json=_body(configuration, description, unique_name),
            )
        )

    def fetch(self, id_or_unique_name: str) -> VoiceV2RecordingConfiguration:
        """Fetch a Recording Configuration by id or ``unique_name`` (GET -> 200)."""
        return VoiceV2RecordingConfiguration.model_validate(
            self._t.request("GET", path("v2", "Configurations", "Recording", id_or_unique_name))
        )

    def list(
        self,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV2RecordingConfigurationList:
        """List Recording Configurations oldest first (GET -> 200, ``{content, meta}``)."""
        return VoiceV2RecordingConfigurationList.model_validate(
            self._t.request(
                "GET",
                path("v2", "Configurations", "Recording"),
                params=_query(page_size, page_token),
            )
        )

    def update(
        self,
        id_or_unique_name: str,
        *,
        configuration: VoiceV2RecordingConfigurationInput,
        description: str | None = None,
        unique_name: str | None = None,
    ) -> VoiceV2RecordingConfiguration:
        """Full-replace a Recording Configuration by id (PUT -> 200; unique_name refused 46007)."""
        return VoiceV2RecordingConfiguration.model_validate(
            self._t.request(
                "PUT",
                path("v2", "Configurations", "Recording", id_or_unique_name),
                json=_body(configuration, description, unique_name),
            )
        )

    def delete(self, id_or_unique_name: str) -> None:
        """Delete a Recording Configuration by id (DELETE -> 204)."""
        self._t.request("DELETE", path("v2", "Configurations", "Recording", id_or_unique_name))


class VoiceV2RecordingConfigurationsAsyncResource:
    """Operations on ``/v2/Configurations/Recording`` (async)."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(
        self,
        *,
        configuration: VoiceV2RecordingConfigurationInput,
        description: str | None = None,
        unique_name: str | None = None,
    ) -> VoiceV2RecordingConfiguration:
        """Create a Recording Configuration (POST -> 201)."""
        return VoiceV2RecordingConfiguration.model_validate(
            await self._t.request(
                "POST",
                path("v2", "Configurations", "Recording"),
                json=_body(configuration, description, unique_name),
            )
        )

    async def fetch(self, id_or_unique_name: str) -> VoiceV2RecordingConfiguration:
        """Fetch a Recording Configuration by id or ``unique_name`` (GET -> 200)."""
        return VoiceV2RecordingConfiguration.model_validate(
            await self._t.request(
                "GET", path("v2", "Configurations", "Recording", id_or_unique_name)
            )
        )

    async def list(
        self,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV2RecordingConfigurationList:
        """List Recording Configurations oldest first (GET -> 200, ``{content, meta}``)."""
        return VoiceV2RecordingConfigurationList.model_validate(
            await self._t.request(
                "GET",
                path("v2", "Configurations", "Recording"),
                params=_query(page_size, page_token),
            )
        )

    async def update(
        self,
        id_or_unique_name: str,
        *,
        configuration: VoiceV2RecordingConfigurationInput,
        description: str | None = None,
        unique_name: str | None = None,
    ) -> VoiceV2RecordingConfiguration:
        """Full-replace a Recording Configuration by id (PUT -> 200)."""
        return VoiceV2RecordingConfiguration.model_validate(
            await self._t.request(
                "PUT",
                path("v2", "Configurations", "Recording", id_or_unique_name),
                json=_body(configuration, description, unique_name),
            )
        )

    async def delete(self, id_or_unique_name: str) -> None:
        """Delete a Recording Configuration by id (DELETE -> 204)."""
        await self._t.request(
            "DELETE", path("v2", "Configurations", "Recording", id_or_unique_name)
        )
