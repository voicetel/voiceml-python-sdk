"""``/Keys`` — account API key CRUD."""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator

from ..models import CreateKeyRequest, Key, KeyList, NewKey, UpdateKeyRequest
from ._base import AsyncResource, Resource


def _page_params(
    *, page: int | None, page_size: int | None, page_token: str | None
) -> dict[str, object]:
    return {"Page": page, "PageSize": page_size, "PageToken": page_token}


def _idempotency_headers(idempotency_key: str | None) -> dict[str, str] | None:
    if idempotency_key is not None and not idempotency_key:
        raise ValueError("idempotency_key must not be empty")
    return {"Idempotency-Key": idempotency_key} if idempotency_key is not None else None


class KeysResource(Resource):
    """``client.keys``."""

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> KeyList:
        return KeyList.model_validate(
            self._t.request(
                "GET",
                self._path("Keys"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def iter(self, *, page_size: int | None = None) -> Iterator[Key]:
        """Lazily yield Keys, following ``next_page_uri`` page by page."""
        yield from self._paginate(self.list(page_size=page_size))

    def create(
        self, *, friendly_name: str | None = None, idempotency_key: str | None = None
    ) -> NewKey:
        body = CreateKeyRequest(friendly_name=friendly_name).to_form()
        return NewKey.model_validate(
            self._t.request(
                "POST",
                self._path("Keys"),
                data=body,
                headers=_idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, sid: str) -> Key:
        return Key.model_validate(self._t.request("GET", self._path("Keys", sid)))

    def update(
        self,
        sid: str,
        *,
        friendly_name: str | None = None,
        idempotency_key: str | None = None,
    ) -> Key:
        body = UpdateKeyRequest(friendly_name=friendly_name).to_form()
        return Key.model_validate(
            self._t.request(
                "POST",
                self._path("Keys", sid),
                data=body,
                headers=_idempotency_headers(idempotency_key),
            )
        )

    def delete(self, sid: str) -> None:
        self._t.request("DELETE", self._path("Keys", sid))


class KeysAsyncResource(AsyncResource):
    """Async counterpart to :class:`KeysResource`."""

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> KeyList:
        return KeyList.model_validate(
            await self._t.request(
                "GET",
                self._path("Keys"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def iter(self, *, page_size: int | None = None) -> AsyncIterator[Key]:
        first = await self.list(page_size=page_size)
        async for item in self._paginate(first):
            yield item

    async def create(
        self, *, friendly_name: str | None = None, idempotency_key: str | None = None
    ) -> NewKey:
        body = CreateKeyRequest(friendly_name=friendly_name).to_form()
        return NewKey.model_validate(
            await self._t.request(
                "POST",
                self._path("Keys"),
                data=body,
                headers=_idempotency_headers(idempotency_key),
            )
        )

    async def fetch(self, sid: str) -> Key:
        return Key.model_validate(await self._t.request("GET", self._path("Keys", sid)))

    async def update(
        self,
        sid: str,
        *,
        friendly_name: str | None = None,
        idempotency_key: str | None = None,
    ) -> Key:
        body = UpdateKeyRequest(friendly_name=friendly_name).to_form()
        return Key.model_validate(
            await self._t.request(
                "POST",
                self._path("Keys", sid),
                data=body,
                headers=_idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, sid: str) -> None:
        await self._t.request("DELETE", self._path("Keys", sid))
