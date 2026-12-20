"""``/Queues`` and ``/Queues/{sid}/Members``."""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator

from ..models import (
    CreateQueueRequest,
    DequeueRequest,
    Queue,
    QueueList,
    QueueMember,
    QueueMemberList,
    UpdateQueueRequest,
)
from ._base import AsyncResource, Resource, idempotency_headers


def _page_params(
    *, page: int | None, page_size: int | None, page_token: str | None
) -> dict[str, object]:
    return {"Page": page, "PageSize": page_size, "PageToken": page_token}


class QueuesResource(Resource):
    def create(self, body: CreateQueueRequest, *, idempotency_key: str | None = None) -> Queue:
        return Queue.model_validate(
            self._t.request(
                "POST",
                self._path("Queues"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> QueueList:
        return QueueList.model_validate(
            self._t.request(
                "GET",
                self._path("Queues"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def iter(self, *, page_size: int | None = None) -> Iterator[Queue]:
        """Lazily yield every queue, following ``next_page_uri`` page by page."""
        yield from self._paginate(self.list(page_size=page_size))

    def get(self, queue_sid: str) -> Queue:
        return Queue.model_validate(self._t.request("GET", self._path("Queues", queue_sid)))

    def update(
        self, queue_sid: str, body: UpdateQueueRequest, *, idempotency_key: str | None = None
    ) -> Queue:
        return Queue.model_validate(
            self._t.request(
                "POST",
                self._path("Queues", queue_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete(self, queue_sid: str) -> None:
        self._t.request("DELETE", self._path("Queues", queue_sid))

    # --- Members ---

    def list_members(
        self,
        queue_sid: str,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> QueueMemberList:
        return QueueMemberList.model_validate(
            self._t.request(
                "GET",
                self._path("Queues", queue_sid, "Members"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def peek_front(self, queue_sid: str) -> QueueMember:
        return QueueMember.model_validate(
            self._t.request("GET", self._path("Queues", queue_sid, "Members", "Front"))
        )

    def dequeue_front(
        self, queue_sid: str, body: DequeueRequest, *, idempotency_key: str | None = None
    ) -> QueueMember:
        return QueueMember.model_validate(
            self._t.request(
                "POST",
                self._path("Queues", queue_sid, "Members", "Front"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def get_member(self, queue_sid: str, call_sid: str) -> QueueMember:
        return QueueMember.model_validate(
            self._t.request("GET", self._path("Queues", queue_sid, "Members", call_sid))
        )

    def dequeue_member(
        self,
        queue_sid: str,
        call_sid: str,
        body: DequeueRequest,
        *,
        idempotency_key: str | None = None,
    ) -> QueueMember:
        return QueueMember.model_validate(
            self._t.request(
                "POST",
                self._path("Queues", queue_sid, "Members", call_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )


class QueuesAsyncResource(AsyncResource):
    async def create(
        self, body: CreateQueueRequest, *, idempotency_key: str | None = None
    ) -> Queue:
        return Queue.model_validate(
            await self._t.request(
                "POST",
                self._path("Queues"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> QueueList:
        return QueueList.model_validate(
            await self._t.request(
                "GET",
                self._path("Queues"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def iter(self, *, page_size: int | None = None) -> AsyncIterator[Queue]:
        """Lazily yield every queue, following ``next_page_uri`` page by page."""
        async for item in self._paginate(await self.list(page_size=page_size)):
            yield item

    async def get(self, queue_sid: str) -> Queue:
        return Queue.model_validate(await self._t.request("GET", self._path("Queues", queue_sid)))

    async def update(
        self, queue_sid: str, body: UpdateQueueRequest, *, idempotency_key: str | None = None
    ) -> Queue:
        return Queue.model_validate(
            await self._t.request(
                "POST",
                self._path("Queues", queue_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, queue_sid: str) -> None:
        await self._t.request("DELETE", self._path("Queues", queue_sid))

    async def list_members(
        self,
        queue_sid: str,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> QueueMemberList:
        return QueueMemberList.model_validate(
            await self._t.request(
                "GET",
                self._path("Queues", queue_sid, "Members"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def peek_front(self, queue_sid: str) -> QueueMember:
        return QueueMember.model_validate(
            await self._t.request("GET", self._path("Queues", queue_sid, "Members", "Front"))
        )

    async def dequeue_front(
        self, queue_sid: str, body: DequeueRequest, *, idempotency_key: str | None = None
    ) -> QueueMember:
        return QueueMember.model_validate(
            await self._t.request(
                "POST",
                self._path("Queues", queue_sid, "Members", "Front"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def get_member(self, queue_sid: str, call_sid: str) -> QueueMember:
        return QueueMember.model_validate(
            await self._t.request("GET", self._path("Queues", queue_sid, "Members", call_sid))
        )

    async def dequeue_member(
        self,
        queue_sid: str,
        call_sid: str,
        body: DequeueRequest,
        *,
        idempotency_key: str | None = None,
    ) -> QueueMember:
        return QueueMember.model_validate(
            await self._t.request(
                "POST",
                self._path("Queues", queue_sid, "Members", call_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )
