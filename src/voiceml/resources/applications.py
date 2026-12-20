"""``/Applications`` resource."""

from __future__ import annotations

from ..models import (
    Application,
    ApplicationList,
    CreateApplicationRequest,
    UpdateApplicationRequest,
)
from ._base import AsyncResource, Resource, idempotency_headers


class ApplicationsResource(Resource):
    def create(
        self, body: CreateApplicationRequest, *, idempotency_key: str | None = None
    ) -> Application:
        return Application.model_validate(
            self._t.request(
                "POST",
                self._path("Applications"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> ApplicationList:
        return ApplicationList.model_validate(
            self._t.request(
                "GET",
                self._path("Applications"),
                params={
                    "FriendlyName": friendly_name,
                    "Page": page,
                    "PageSize": page_size,
                    "PageToken": page_token,
                },
            )
        )

    def get(self, application_sid: str) -> Application:
        return Application.model_validate(
            self._t.request("GET", self._path("Applications", application_sid))
        )

    def update(
        self,
        application_sid: str,
        body: UpdateApplicationRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Application:
        return Application.model_validate(
            self._t.request(
                "POST",
                self._path("Applications", application_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete(self, application_sid: str) -> None:
        self._t.request("DELETE", self._path("Applications", application_sid))


class ApplicationsAsyncResource(AsyncResource):
    async def create(
        self, body: CreateApplicationRequest, *, idempotency_key: str | None = None
    ) -> Application:
        return Application.model_validate(
            await self._t.request(
                "POST",
                self._path("Applications"),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> ApplicationList:
        return ApplicationList.model_validate(
            await self._t.request(
                "GET",
                self._path("Applications"),
                params={
                    "FriendlyName": friendly_name,
                    "Page": page,
                    "PageSize": page_size,
                    "PageToken": page_token,
                },
            )
        )

    async def get(self, application_sid: str) -> Application:
        return Application.model_validate(
            await self._t.request("GET", self._path("Applications", application_sid))
        )

    async def update(
        self,
        application_sid: str,
        body: UpdateApplicationRequest,
        *,
        idempotency_key: str | None = None,
    ) -> Application:
        return Application.model_validate(
            await self._t.request(
                "POST",
                self._path("Applications", application_sid),
                data=body.to_form(),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, application_sid: str) -> None:
        await self._t.request("DELETE", self._path("Applications", application_sid))
