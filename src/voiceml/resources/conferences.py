"""``/Conferences`` and ``/Conferences/{sid}/Participants``, ``/Conferences/{sid}/Recordings``."""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator

from ..models import (
    Conference,
    ConferenceList,
    ConferenceStatus,
    CreateParticipantRequest,
    EndConferenceRequest,
    Participant,
    ParticipantList,
    Recording,
    RecordingList,
    StartConferenceRecordingRequest,
    UpdateConferenceRecordingRequest,
    UpdateParticipantRequest,
    UpdateRecordingRequest,
)
from ._base import AsyncResource, Resource, idempotency_headers


def _conference_list_params(
    *,
    friendly_name: str | None,
    status: ConferenceStatus | None,
    date_created: str | None,
    date_created_lt: str | None,
    date_created_gt: str | None,
    date_updated: str | None,
    date_updated_lt: str | None,
    date_updated_gt: str | None,
    page: int | None,
    page_size: int | None,
    page_token: str | None,
) -> dict[str, object]:
    return {
        "FriendlyName": friendly_name,
        "Status": status,
        "DateCreated": date_created,
        "DateCreated<": date_created_lt,
        "DateCreated>": date_created_gt,
        "DateUpdated": date_updated,
        "DateUpdated<": date_updated_lt,
        "DateUpdated>": date_updated_gt,
        "Page": page,
        "PageSize": page_size,
        "PageToken": page_token,
    }


def _participant_list_params(
    *,
    muted: bool | None,
    hold: bool | None,
    coaching: bool | None,
    page: int | None,
    page_size: int | None,
    page_token: str | None,
) -> dict[str, object]:
    return {
        "Muted": muted,
        "Hold": hold,
        "Coaching": coaching,
        "Page": page,
        "PageSize": page_size,
        "PageToken": page_token,
    }


def _page_params(
    *, page: int | None, page_size: int | None, page_token: str | None
) -> dict[str, object]:
    return {"Page": page, "PageSize": page_size, "PageToken": page_token}


class ConferencesResource(Resource):
    """Operations on live conferences and their participants/recordings."""

    def list(
        self,
        *,
        friendly_name: str | None = None,
        status: ConferenceStatus | None = None,
        date_created: str | None = None,
        date_created_lt: str | None = None,
        date_created_gt: str | None = None,
        date_updated: str | None = None,
        date_updated_lt: str | None = None,
        date_updated_gt: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> ConferenceList:
        return ConferenceList.model_validate(
            self._t.request(
                "GET",
                self._path("Conferences"),
                params=_conference_list_params(
                    friendly_name=friendly_name,
                    status=status,
                    date_created=date_created,
                    date_created_lt=date_created_lt,
                    date_created_gt=date_created_gt,
                    date_updated=date_updated,
                    date_updated_lt=date_updated_lt,
                    date_updated_gt=date_updated_gt,
                    page=page,
                    page_size=page_size,
                    page_token=page_token,
                ),
            )
        )

    def iter(
        self,
        *,
        friendly_name: str | None = None,
        status: ConferenceStatus | None = None,
        date_created: str | None = None,
        date_created_lt: str | None = None,
        date_created_gt: str | None = None,
        date_updated: str | None = None,
        date_updated_lt: str | None = None,
        date_updated_gt: str | None = None,
        page_size: int | None = None,
    ) -> Iterator[Conference]:
        """Lazily yield conferences, following ``next_page_uri`` page by page.

        One request per page, issued as the iterator is consumed; stopping early
        issues no further requests.
        """
        yield from self._paginate(
            self.list(
                friendly_name=friendly_name,
                status=status,
                date_created=date_created,
                date_created_lt=date_created_lt,
                date_created_gt=date_created_gt,
                date_updated=date_updated,
                date_updated_lt=date_updated_lt,
                date_updated_gt=date_updated_gt,
                page_size=page_size,
            )
        )

    def get(self, conference_sid: str) -> Conference:
        return Conference.model_validate(
            self._t.request("GET", self._path("Conferences", conference_sid))
        )

    def end(
        self,
        conference_sid: str,
        body: EndConferenceRequest | None = None,
        *,
        idempotency_key: str | None = None,
    ) -> Conference:
        payload = (body or EndConferenceRequest(status="completed")).to_form()
        return Conference.model_validate(
            self._t.request(
                "POST",
                self._path("Conferences", conference_sid),
                data=payload,
                headers=idempotency_headers(idempotency_key),
            )
        )

    # --- Participants ---

    def create_participant(
        self,
        conference_sid: str,
        body: CreateParticipantRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Participant:
        return Participant.model_validate(
            self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Participants"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def list_participants(
        self,
        conference_sid: str,
        *,
        muted: bool | None = None,
        hold: bool | None = None,
        coaching: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> ParticipantList:
        return ParticipantList.model_validate(
            self._t.request(
                "GET",
                self._path("Conferences", conference_sid, "Participants"),
                params=_participant_list_params(
                    muted=muted,
                    hold=hold,
                    coaching=coaching,
                    page=page,
                    page_size=page_size,
                    page_token=page_token,
                ),
            )
        )

    def get_participant(self, conference_sid: str, call_sid: str) -> Participant:
        return Participant.model_validate(
            self._t.request(
                "GET", self._path("Conferences", conference_sid, "Participants", call_sid)
            )
        )

    def update_participant(
        self,
        conference_sid: str,
        call_sid: str,
        body: UpdateParticipantRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Participant:
        return Participant.model_validate(
            self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Participants", call_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def kick_participant(self, conference_sid: str, call_sid: str) -> None:
        self._t.request(
            "DELETE", self._path("Conferences", conference_sid, "Participants", call_sid)
        )

    # --- Recordings ---

    def list_recordings(
        self,
        conference_sid: str,
        *,
        date_created: str | None = None,
        date_created_lt: str | None = None,
        date_created_gt: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> RecordingList:
        return RecordingList.model_validate(
            self._t.request(
                "GET",
                self._path("Conferences", conference_sid, "Recordings"),
                params={
                    "DateCreated": date_created,
                    "DateCreated<": date_created_lt,
                    "DateCreated>": date_created_gt,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    def start_recording(
        self,
        conference_sid: str,
        body: StartConferenceRecordingRequest | None = None,
        *,
        idempotency_key: str | None = None,
    ) -> Recording:
        """Start recording a live conference."""
        return Recording.model_validate(
            self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Recordings"),
                data=body.to_form() if body else None,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def get_recording(self, conference_sid: str, recording_sid: str) -> Recording:
        return Recording.model_validate(
            self._t.request(
                "GET",
                self._path("Conferences", conference_sid, "Recordings", recording_sid),
            )
        )

    def update_recording(
        self,
        conference_sid: str,
        recording_sid: str,
        body: UpdateConferenceRecordingRequest | UpdateRecordingRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Recording:
        """Stop / pause / resume a conference recording (``Status`` + ``PauseBehavior``)."""
        form = UpdateConferenceRecordingRequest(
            status=body.status, pause_behavior=body.pause_behavior
        ).to_form()
        return Recording.model_validate(
            self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Recordings", recording_sid),
                data=form,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete_recording(self, conference_sid: str, recording_sid: str) -> None:
        self._t.request(
            "DELETE",
            self._path("Conferences", conference_sid, "Recordings", recording_sid),
        )


class ConferencesAsyncResource(AsyncResource):
    async def list(
        self,
        *,
        friendly_name: str | None = None,
        status: ConferenceStatus | None = None,
        date_created: str | None = None,
        date_created_lt: str | None = None,
        date_created_gt: str | None = None,
        date_updated: str | None = None,
        date_updated_lt: str | None = None,
        date_updated_gt: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> ConferenceList:
        return ConferenceList.model_validate(
            await self._t.request(
                "GET",
                self._path("Conferences"),
                params=_conference_list_params(
                    friendly_name=friendly_name,
                    status=status,
                    date_created=date_created,
                    date_created_lt=date_created_lt,
                    date_created_gt=date_created_gt,
                    date_updated=date_updated,
                    date_updated_lt=date_updated_lt,
                    date_updated_gt=date_updated_gt,
                    page=page,
                    page_size=page_size,
                    page_token=page_token,
                ),
            )
        )

    async def iter(
        self,
        *,
        friendly_name: str | None = None,
        status: ConferenceStatus | None = None,
        date_created: str | None = None,
        date_created_lt: str | None = None,
        date_created_gt: str | None = None,
        date_updated: str | None = None,
        date_updated_lt: str | None = None,
        date_updated_gt: str | None = None,
        page_size: int | None = None,
    ) -> AsyncIterator[Conference]:
        """Lazily yield conferences, following ``next_page_uri`` page by page.

        One request per page, issued as the iterator is consumed; stopping early
        issues no further requests.
        """
        first = await self.list(
            friendly_name=friendly_name,
            status=status,
            date_created=date_created,
            date_created_lt=date_created_lt,
            date_created_gt=date_created_gt,
            date_updated=date_updated,
            date_updated_lt=date_updated_lt,
            date_updated_gt=date_updated_gt,
            page_size=page_size,
        )
        async for item in self._paginate(first):
            yield item

    async def get(self, conference_sid: str) -> Conference:
        return Conference.model_validate(
            await self._t.request("GET", self._path("Conferences", conference_sid))
        )

    async def end(
        self,
        conference_sid: str,
        body: EndConferenceRequest | None = None,
        *,
        idempotency_key: str | None = None,
    ) -> Conference:
        payload = (body or EndConferenceRequest(status="completed")).to_form()
        return Conference.model_validate(
            await self._t.request(
                "POST",
                self._path("Conferences", conference_sid),
                data=payload,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def create_participant(
        self,
        conference_sid: str,
        body: CreateParticipantRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Participant:
        return Participant.model_validate(
            await self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Participants"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def list_participants(
        self,
        conference_sid: str,
        *,
        muted: bool | None = None,
        hold: bool | None = None,
        coaching: bool | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> ParticipantList:
        return ParticipantList.model_validate(
            await self._t.request(
                "GET",
                self._path("Conferences", conference_sid, "Participants"),
                params=_participant_list_params(
                    muted=muted,
                    hold=hold,
                    coaching=coaching,
                    page=page,
                    page_size=page_size,
                    page_token=page_token,
                ),
            )
        )

    async def get_participant(self, conference_sid: str, call_sid: str) -> Participant:
        return Participant.model_validate(
            await self._t.request(
                "GET", self._path("Conferences", conference_sid, "Participants", call_sid)
            )
        )

    async def update_participant(
        self,
        conference_sid: str,
        call_sid: str,
        body: UpdateParticipantRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Participant:
        return Participant.model_validate(
            await self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Participants", call_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def kick_participant(self, conference_sid: str, call_sid: str) -> None:
        await self._t.request(
            "DELETE", self._path("Conferences", conference_sid, "Participants", call_sid)
        )

    async def list_recordings(
        self,
        conference_sid: str,
        *,
        date_created: str | None = None,
        date_created_lt: str | None = None,
        date_created_gt: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> RecordingList:
        return RecordingList.model_validate(
            await self._t.request(
                "GET",
                self._path("Conferences", conference_sid, "Recordings"),
                params={
                    "DateCreated": date_created,
                    "DateCreated<": date_created_lt,
                    "DateCreated>": date_created_gt,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    async def start_recording(
        self,
        conference_sid: str,
        body: StartConferenceRecordingRequest | None = None,
        *,
        idempotency_key: str | None = None,
    ) -> Recording:
        """Start recording a live conference."""
        return Recording.model_validate(
            await self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Recordings"),
                data=body.to_form() if body else None,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def get_recording(self, conference_sid: str, recording_sid: str) -> Recording:
        return Recording.model_validate(
            await self._t.request(
                "GET",
                self._path("Conferences", conference_sid, "Recordings", recording_sid),
            )
        )

    async def update_recording(
        self,
        conference_sid: str,
        recording_sid: str,
        body: UpdateConferenceRecordingRequest | UpdateRecordingRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Recording:
        """Stop / pause / resume a conference recording (``Status`` + ``PauseBehavior``)."""
        form = UpdateConferenceRecordingRequest(
            status=body.status, pause_behavior=body.pause_behavior
        ).to_form()
        return Recording.model_validate(
            await self._t.request(
                "POST",
                self._path("Conferences", conference_sid, "Recordings", recording_sid),
                data=form,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete_recording(self, conference_sid: str, recording_sid: str) -> None:
        await self._t.request(
            "DELETE",
            self._path("Conferences", conference_sid, "Recordings", recording_sid),
        )
