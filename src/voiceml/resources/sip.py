"""``/SIP/*`` REST surface — SIP Trunking (Twilio-compatible).

Three top-level sub-resources live under ``client.sip``:

- ``client.sip.domains`` — :class:`SipDomainsResource`
- ``client.sip.credential_lists`` — :class:`SipCredentialListsResource`
- ``client.sip.ip_access_control_lists`` — :class:`SipIpAccessControlListsResource`

Per-resource sub-collections (credentials within a CredentialList, IP
addresses within an IpAccessControlList, mappings under a domain) are
exposed as factory methods that take the parent sid and return a
purpose-built sub-resource instance::

    client.sip.credential_lists.credentials(credential_list_sid).list()
    client.sip.ip_access_control_lists.ip_addresses(ipacl_sid).create(…)
    client.sip.domains.credential_list_mappings(domain_sid).list()
    client.sip.domains.auth.calls.credential_list_mappings(domain_sid).list()
    client.sip.domains.auth.registrations.credential_list_mappings(domain_sid).list()

The factory pattern keeps method discovery flat (one call into the parent
plus one call into the sub-resource) without exploding the sub-resource
classes into a Cartesian product of all possible parent sids.
"""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator

from .._http import AsyncTransport, Transport, _ScopedTransport
from ..models import (
    CreateSipCredentialListMappingRequest,
    CreateSipCredentialListRequest,
    CreateSipCredentialRequest,
    CreateSipDomainRequest,
    CreateSipIpAccessControlListMappingRequest,
    CreateSipIpAccessControlListRequest,
    CreateSipIpAddressRequest,
    CreateSipProvisionCodeRequest,
    SipCredential,
    SipCredentialList,
    SipCredentialListList,
    SipCredentialListMappingList,
    SipCredentialListPage,
    SipDomain,
    SipDomainList,
    SipDomainMapping,
    SipDomainRecording,
    SipDomainRecordingMode,
    SipDomainRecordingTrim,
    SipDomainTransferCallerId,
    SipDomainTransferMode,
    SipIpAccessControlList,
    SipIpAccessControlListList,
    SipIpAccessControlListMappingList,
    SipIpAddress,
    SipIpAddressList,
    SipMessageWaiting,
    SipProvisionCode,
    SipRegistration,
    SipRegistrationList,
    UpdateSipCredentialListRequest,
    UpdateSipCredentialRequest,
    UpdateSipDomainRecordingRequest,
    UpdateSipDomainRequest,
    UpdateSipIpAccessControlListRequest,
    UpdateSipIpAddressRequest,
    UpdateSipMessageWaitingRequest,
)
from ..models.calls import HttpMethod
from ._base import AsyncResource, Resource, idempotency_headers

# ---------------------------------------------------------------------------
# Shared param/body builders
# ---------------------------------------------------------------------------


def _page_params(
    *, page: int | None, page_size: int | None, page_token: str | None
) -> dict[str, object]:
    return {"Page": page, "PageSize": page_size, "PageToken": page_token}


def _create_domain_form(
    domain_name: str,
    friendly_name: str | None = None,
    voice_url: str | None = None,
    voice_method: str | None = None,
    voice_fallback_url: str | None = None,
    voice_fallback_method: str | None = None,
    voice_status_callback_url: str | None = None,
    voice_status_callback_method: str | None = None,
    sip_registration: bool | None = None,
    secure: bool | None = None,
    emergency_calling_enabled: bool | None = None,
    byoc_trunk_sid: str | None = None,
    emergency_caller_sid: str | None = None,
    transfer_caller_id: SipDomainTransferCallerId | None = None,
    transfer_mode: SipDomainTransferMode | None = None,
) -> dict[str, object]:
    return CreateSipDomainRequest(
        domain_name=domain_name,
        friendly_name=friendly_name,
        voice_url=voice_url,
        voice_method=voice_method,
        voice_fallback_url=voice_fallback_url,
        voice_fallback_method=voice_fallback_method,
        voice_status_callback_url=voice_status_callback_url,
        voice_status_callback_method=voice_status_callback_method,
        sip_registration=sip_registration,
        secure=secure,
        emergency_calling_enabled=emergency_calling_enabled,
        byoc_trunk_sid=byoc_trunk_sid,
        emergency_caller_sid=emergency_caller_sid,
        transfer_caller_id=transfer_caller_id,
        transfer_mode=transfer_mode,
    ).to_form()


def _update_domain_form(
    friendly_name: str | None = None,
    voice_url: str | None = None,
    voice_method: str | None = None,
    voice_fallback_url: str | None = None,
    voice_fallback_method: str | None = None,
    voice_status_callback_url: str | None = None,
    voice_status_callback_method: str | None = None,
    sip_registration: bool | None = None,
    secure: bool | None = None,
    emergency_calling_enabled: bool | None = None,
    byoc_trunk_sid: str | None = None,
    emergency_caller_sid: str | None = None,
    transfer_caller_id: SipDomainTransferCallerId | None = None,
    transfer_mode: SipDomainTransferMode | None = None,
) -> dict[str, object]:
    return UpdateSipDomainRequest(
        friendly_name=friendly_name,
        voice_url=voice_url,
        voice_method=voice_method,
        voice_fallback_url=voice_fallback_url,
        voice_fallback_method=voice_fallback_method,
        voice_status_callback_url=voice_status_callback_url,
        voice_status_callback_method=voice_status_callback_method,
        sip_registration=sip_registration,
        secure=secure,
        emergency_calling_enabled=emergency_calling_enabled,
        byoc_trunk_sid=byoc_trunk_sid,
        emergency_caller_sid=emergency_caller_sid,
        transfer_caller_id=transfer_caller_id,
        transfer_mode=transfer_mode,
    ).to_form()


# ===========================================================================
# Sync resources
# ===========================================================================


class _SipDomainCredentialListMappingsResource(Resource):
    """Per-domain CredentialList mappings under ``/SIP/Domains/{Sid}/CredentialListMappings``."""

    def __init__(
        self,
        transport: Transport | _ScopedTransport,
        domain_sid: str,
        *,
        auth_segment: str | None = None,
    ) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid
        self._auth_segment = auth_segment

    def _root(self, *tail: str) -> str:
        if self._auth_segment:
            return self._path(
                "SIP",
                "Domains",
                self._domain_sid,
                "Auth",
                self._auth_segment,
                "CredentialListMappings",
                *tail,
            )
        return self._path("SIP", "Domains", self._domain_sid, "CredentialListMappings", *tail)

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipCredentialListMappingList:
        return SipCredentialListMappingList.model_validate(
            self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def create(
        self,
        *,
        credential_list_sid: str,
        idempotency_key: str | None = None,
    ) -> SipDomainMapping:
        body = CreateSipCredentialListMappingRequest(
            credential_list_sid=credential_list_sid
        ).to_form()
        return SipDomainMapping.model_validate(
            self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, mapping_sid: str) -> SipDomainMapping:
        return SipDomainMapping.model_validate(self._t.request("GET", self._root(mapping_sid)))

    def delete(self, mapping_sid: str) -> None:
        self._t.request("DELETE", self._root(mapping_sid))


class _SipDomainIpAccessControlListMappingsResource(Resource):
    """Per-domain IpAccessControlList mappings."""

    def __init__(
        self,
        transport: Transport | _ScopedTransport,
        domain_sid: str,
        *,
        auth_segment: str | None = None,
    ) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid
        self._auth_segment = auth_segment

    def _root(self, *tail: str) -> str:
        if self._auth_segment:
            return self._path(
                "SIP",
                "Domains",
                self._domain_sid,
                "Auth",
                self._auth_segment,
                "IpAccessControlListMappings",
                *tail,
            )
        return self._path("SIP", "Domains", self._domain_sid, "IpAccessControlListMappings", *tail)

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipIpAccessControlListMappingList:
        return SipIpAccessControlListMappingList.model_validate(
            self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def create(
        self,
        *,
        ip_access_control_list_sid: str,
        idempotency_key: str | None = None,
    ) -> SipDomainMapping:
        body = CreateSipIpAccessControlListMappingRequest(
            ip_access_control_list_sid=ip_access_control_list_sid
        ).to_form()
        return SipDomainMapping.model_validate(
            self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, mapping_sid: str) -> SipDomainMapping:
        return SipDomainMapping.model_validate(self._t.request("GET", self._root(mapping_sid)))

    def delete(self, mapping_sid: str) -> None:
        self._t.request("DELETE", self._root(mapping_sid))


class _SipDomainAuthCallsResource:
    """Holder for ``client.sip.domains.auth.calls.*`` sub-resources."""

    def __init__(self, transport: Transport | _ScopedTransport) -> None:
        self._t = transport

    def credential_list_mappings(self, domain_sid: str) -> _SipDomainCredentialListMappingsResource:
        return _SipDomainCredentialListMappingsResource(self._t, domain_sid, auth_segment="Calls")

    def ip_access_control_list_mappings(
        self, domain_sid: str
    ) -> _SipDomainIpAccessControlListMappingsResource:
        return _SipDomainIpAccessControlListMappingsResource(
            self._t, domain_sid, auth_segment="Calls"
        )


class _SipDomainAuthRegistrationsResource:
    """Holder for ``client.sip.domains.auth.registrations.*`` sub-resources.

    Only credential-list mappings exist on the registrations
    side (no IP-ACL counterpart).
    """

    def __init__(self, transport: Transport | _ScopedTransport) -> None:
        self._t = transport

    def credential_list_mappings(self, domain_sid: str) -> _SipDomainCredentialListMappingsResource:
        return _SipDomainCredentialListMappingsResource(
            self._t, domain_sid, auth_segment="Registrations"
        )


class _SipDomainAuthResource:
    """Holder for ``client.sip.domains.auth.{calls,registrations}``."""

    def __init__(self, transport: Transport | _ScopedTransport) -> None:
        self.calls = _SipDomainAuthCallsResource(transport)
        self.registrations = _SipDomainAuthRegistrationsResource(transport)


class _SipDomainRecordingResource(Resource):
    """Recording policy for one SIP Domain."""

    def __init__(self, transport: Transport | _ScopedTransport, domain_sid: str) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid

    def _root(self) -> str:
        return self._path("SIP", "Domains", self._domain_sid, "Recording")

    def fetch(self) -> SipDomainRecording:
        return SipDomainRecording.model_validate(self._t.request("GET", self._root()))

    def update(
        self,
        *,
        mode: SipDomainRecordingMode | None = None,
        trim: SipDomainRecordingTrim | None = None,
    ) -> SipDomainRecording:
        body = UpdateSipDomainRecordingRequest(mode=mode, trim=trim).to_form()
        return SipDomainRecording.model_validate(self._t.request("POST", self._root(), data=body))


class _SipDomainMessageWaitingResource(Resource):
    """Voicemail message-waiting counts for one SIP Domain user."""

    def __init__(
        self, transport: Transport | _ScopedTransport, domain_sid: str, username: str
    ) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid
        self._username = username

    def _root(self) -> str:
        return self._path("SIP", "Domains", self._domain_sid, "MessageWaiting", self._username)

    def fetch(self) -> SipMessageWaiting:
        return SipMessageWaiting.model_validate(self._t.request("GET", self._root()))

    def update(
        self,
        *,
        new_messages: int | None = None,
        old_messages: int | None = None,
    ) -> SipMessageWaiting:
        body = UpdateSipMessageWaitingRequest(
            new_messages=new_messages, old_messages=old_messages
        ).to_form()
        return SipMessageWaiting.model_validate(self._t.request("POST", self._root(), data=body))

    def delete(self) -> None:
        self._t.request("DELETE", self._root())


class SipDomainsResource(Resource):
    """Operations on ``/SIP/Domains``."""

    def __init__(self, transport: Transport | _ScopedTransport) -> None:
        super().__init__(transport)
        self.auth = _SipDomainAuthResource(transport)

    def recording(self, domain_sid: str) -> _SipDomainRecordingResource:
        return _SipDomainRecordingResource(self._t, domain_sid)

    def message_waiting(self, domain_sid: str, username: str) -> _SipDomainMessageWaitingResource:
        return _SipDomainMessageWaitingResource(self._t, domain_sid, username)

    def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipDomainList:
        return SipDomainList.model_validate(
            self._t.request(
                "GET",
                self._path("SIP", "Domains"),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    def create(
        self,
        *,
        domain_name: str,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        voice_status_callback_url: str | None = None,
        voice_status_callback_method: HttpMethod | None = None,
        sip_registration: bool | None = None,
        secure: bool | None = None,
        emergency_calling_enabled: bool | None = None,
        byoc_trunk_sid: str | None = None,
        emergency_caller_sid: str | None = None,
        transfer_caller_id: SipDomainTransferCallerId | None = None,
        transfer_mode: SipDomainTransferMode | None = None,
        idempotency_key: str | None = None,
    ) -> SipDomain:
        return SipDomain.model_validate(
            self._t.request(
                "POST",
                self._path("SIP", "Domains"),
                data=_create_domain_form(
                    domain_name=domain_name,
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    voice_status_callback_url=voice_status_callback_url,
                    voice_status_callback_method=voice_status_callback_method,
                    sip_registration=sip_registration,
                    secure=secure,
                    emergency_calling_enabled=emergency_calling_enabled,
                    byoc_trunk_sid=byoc_trunk_sid,
                    emergency_caller_sid=emergency_caller_sid,
                    transfer_caller_id=transfer_caller_id,
                    transfer_mode=transfer_mode,
                ),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, domain_sid: str) -> SipDomain:
        return SipDomain.model_validate(
            self._t.request("GET", self._path("SIP", "Domains", domain_sid))
        )

    def update(
        self,
        domain_sid: str,
        *,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        voice_status_callback_url: str | None = None,
        voice_status_callback_method: HttpMethod | None = None,
        sip_registration: bool | None = None,
        secure: bool | None = None,
        emergency_calling_enabled: bool | None = None,
        byoc_trunk_sid: str | None = None,
        emergency_caller_sid: str | None = None,
        transfer_caller_id: SipDomainTransferCallerId | None = None,
        transfer_mode: SipDomainTransferMode | None = None,
        idempotency_key: str | None = None,
    ) -> SipDomain:
        return SipDomain.model_validate(
            self._t.request(
                "POST",
                self._path("SIP", "Domains", domain_sid),
                data=_update_domain_form(
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    voice_status_callback_url=voice_status_callback_url,
                    voice_status_callback_method=voice_status_callback_method,
                    sip_registration=sip_registration,
                    secure=secure,
                    emergency_calling_enabled=emergency_calling_enabled,
                    byoc_trunk_sid=byoc_trunk_sid,
                    emergency_caller_sid=emergency_caller_sid,
                    transfer_caller_id=transfer_caller_id,
                    transfer_mode=transfer_mode,
                ),
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete(self, domain_sid: str) -> None:
        self._t.request("DELETE", self._path("SIP", "Domains", domain_sid))

    def iter(
        self,
        *,
        friendly_name: str | None = None,
        page_size: int | None = None,
    ) -> Iterator[SipDomain]:
        """Lazily yield SIP domains, following ``next_page_uri`` page by page.

        One request per page, issued as the iterator is consumed; stopping early
        issues no further requests.
        """
        yield from self._paginate(self.list(friendly_name=friendly_name, page_size=page_size))

    def credential_list_mappings(self, domain_sid: str) -> _SipDomainCredentialListMappingsResource:
        return _SipDomainCredentialListMappingsResource(self._t, domain_sid)

    def ip_access_control_list_mappings(
        self, domain_sid: str
    ) -> _SipDomainIpAccessControlListMappingsResource:
        return _SipDomainIpAccessControlListMappingsResource(self._t, domain_sid)


class _SipCredentialsResource(Resource):
    """Per-CredentialList credentials under ``/SIP/CredentialLists/{Sid}/Credentials``."""

    def __init__(self, transport: Transport | _ScopedTransport, credential_list_sid: str) -> None:
        super().__init__(transport)
        self._cl_sid = credential_list_sid

    def _root(self, *tail: str) -> str:
        return self._path("SIP", "CredentialLists", self._cl_sid, "Credentials", *tail)

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipCredentialListPage:
        return SipCredentialListPage.model_validate(
            self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def create(
        self,
        *,
        username: str,
        password: str,
        idempotency_key: str | None = None,
    ) -> SipCredential:
        body = CreateSipCredentialRequest(username=username, password=password).to_form()
        return SipCredential.model_validate(
            self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, credential_sid: str) -> SipCredential:
        return SipCredential.model_validate(self._t.request("GET", self._root(credential_sid)))

    def update(
        self,
        credential_sid: str,
        *,
        password: str,
        idempotency_key: str | None = None,
    ) -> SipCredential:
        body = UpdateSipCredentialRequest(password=password).to_form()
        return SipCredential.model_validate(
            self._t.request(
                "POST",
                self._root(credential_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete(self, credential_sid: str) -> None:
        self._t.request("DELETE", self._root(credential_sid))

    def provision_code(
        self,
        credential_sid: str,
        *,
        domain: str,
        idempotency_key: str | None = None,
    ) -> SipProvisionCode:
        """Mint a single-use 30-day activation code for a SIP device."""
        body = CreateSipProvisionCodeRequest(domain=domain).to_form()
        return SipProvisionCode.model_validate(
            self._t.request(
                "POST",
                self._root(credential_sid, "ProvisionCodes"),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete_provision_code(self, credential_sid: str, provision_code_sid: str) -> None:
        """Revoke a device provisioning activation code."""
        self._t.request("DELETE", self._root(credential_sid, "ProvisionCodes", provision_code_sid))


class SipCredentialListsResource(Resource):
    """Operations on ``/SIP/CredentialLists``."""

    def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipCredentialListList:
        return SipCredentialListList.model_validate(
            self._t.request(
                "GET",
                self._path("SIP", "CredentialLists"),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    def create(
        self,
        *,
        friendly_name: str,
        idempotency_key: str | None = None,
    ) -> SipCredentialList:
        body = CreateSipCredentialListRequest(friendly_name=friendly_name).to_form()
        return SipCredentialList.model_validate(
            self._t.request(
                "POST",
                self._path("SIP", "CredentialLists"),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, credential_list_sid: str) -> SipCredentialList:
        return SipCredentialList.model_validate(
            self._t.request("GET", self._path("SIP", "CredentialLists", credential_list_sid))
        )

    def update(
        self,
        credential_list_sid: str,
        *,
        friendly_name: str | None = None,
        idempotency_key: str | None = None,
    ) -> SipCredentialList:
        body = UpdateSipCredentialListRequest(friendly_name=friendly_name).to_form()
        return SipCredentialList.model_validate(
            self._t.request(
                "POST",
                self._path("SIP", "CredentialLists", credential_list_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete(self, credential_list_sid: str) -> None:
        self._t.request("DELETE", self._path("SIP", "CredentialLists", credential_list_sid))

    def credentials(self, credential_list_sid: str) -> _SipCredentialsResource:
        return _SipCredentialsResource(self._t, credential_list_sid)


class _SipIpAddressesResource(Resource):
    """Per-IpAccessControlList addresses under ``/SIP/IpAccessControlLists/{Sid}/IpAddresses``."""

    def __init__(self, transport: Transport | _ScopedTransport, ipacl_sid: str) -> None:
        super().__init__(transport)
        self._ipacl_sid = ipacl_sid

    def _root(self, *tail: str) -> str:
        return self._path("SIP", "IpAccessControlLists", self._ipacl_sid, "IpAddresses", *tail)

    def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipIpAddressList:
        return SipIpAddressList.model_validate(
            self._t.request(
                "GET",
                self._root(),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    def create(
        self,
        *,
        friendly_name: str,
        ip_address: str,
        cidr_prefix_length: int | None = None,
        idempotency_key: str | None = None,
    ) -> SipIpAddress:
        body = CreateSipIpAddressRequest(
            friendly_name=friendly_name,
            ip_address=ip_address,
            cidr_prefix_length=cidr_prefix_length,
        ).to_form()
        return SipIpAddress.model_validate(
            self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, ip_address_sid: str) -> SipIpAddress:
        return SipIpAddress.model_validate(self._t.request("GET", self._root(ip_address_sid)))

    def update(
        self,
        ip_address_sid: str,
        *,
        friendly_name: str | None = None,
        ip_address: str | None = None,
        cidr_prefix_length: int | None = None,
        idempotency_key: str | None = None,
    ) -> SipIpAddress:
        body = UpdateSipIpAddressRequest(
            friendly_name=friendly_name,
            ip_address=ip_address,
            cidr_prefix_length=cidr_prefix_length,
        ).to_form()
        return SipIpAddress.model_validate(
            self._t.request(
                "POST",
                self._root(ip_address_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete(self, ip_address_sid: str) -> None:
        self._t.request("DELETE", self._root(ip_address_sid))


class SipIpAccessControlListsResource(Resource):
    """Operations on ``/SIP/IpAccessControlLists``."""

    def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipIpAccessControlListList:
        return SipIpAccessControlListList.model_validate(
            self._t.request(
                "GET",
                self._path("SIP", "IpAccessControlLists"),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    def create(
        self,
        *,
        friendly_name: str,
        idempotency_key: str | None = None,
    ) -> SipIpAccessControlList:
        body = CreateSipIpAccessControlListRequest(friendly_name=friendly_name).to_form()
        return SipIpAccessControlList.model_validate(
            self._t.request(
                "POST",
                self._path("SIP", "IpAccessControlLists"),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def fetch(self, ipacl_sid: str) -> SipIpAccessControlList:
        return SipIpAccessControlList.model_validate(
            self._t.request("GET", self._path("SIP", "IpAccessControlLists", ipacl_sid))
        )

    def update(
        self,
        ipacl_sid: str,
        *,
        friendly_name: str | None = None,
        idempotency_key: str | None = None,
    ) -> SipIpAccessControlList:
        body = UpdateSipIpAccessControlListRequest(friendly_name=friendly_name).to_form()
        return SipIpAccessControlList.model_validate(
            self._t.request(
                "POST",
                self._path("SIP", "IpAccessControlLists", ipacl_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    def delete(self, ipacl_sid: str) -> None:
        self._t.request("DELETE", self._path("SIP", "IpAccessControlLists", ipacl_sid))

    def ip_addresses(self, ipacl_sid: str) -> _SipIpAddressesResource:
        return _SipIpAddressesResource(self._t, ipacl_sid)


class SipRegistrationsResource(Resource):
    """``client.sip.registrations`` — ``GET /SIP/Registrations`` (current SIP registrations)."""

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipRegistrationList:
        return SipRegistrationList.model_validate(
            self._t.request(
                "GET",
                self._path("SIP", "Registrations"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def iter(self, *, page_size: int | None = None) -> Iterator[SipRegistration]:
        """Lazily yield registrations, following ``next_page_uri`` page by page."""
        yield from self._paginate(self.list(page_size=page_size))


class SipResource:
    """Top-level holder for ``client.sip.{domains,credential_lists,ip_access_control_lists,
    registrations}``."""

    def __init__(self, transport: Transport | _ScopedTransport) -> None:
        self.domains = SipDomainsResource(transport)
        self.credential_lists = SipCredentialListsResource(transport)
        self.ip_access_control_lists = SipIpAccessControlListsResource(transport)
        self.registrations = SipRegistrationsResource(transport)


# ===========================================================================
# Async resources — same surface; methods are awaitable.
# ===========================================================================


class _AsyncSipDomainCredentialListMappingsResource(AsyncResource):
    def __init__(
        self,
        transport: AsyncTransport | _ScopedTransport,
        domain_sid: str,
        *,
        auth_segment: str | None = None,
    ) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid
        self._auth_segment = auth_segment

    def _root(self, *tail: str) -> str:
        if self._auth_segment:
            return self._path(
                "SIP",
                "Domains",
                self._domain_sid,
                "Auth",
                self._auth_segment,
                "CredentialListMappings",
                *tail,
            )
        return self._path("SIP", "Domains", self._domain_sid, "CredentialListMappings", *tail)

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipCredentialListMappingList:
        return SipCredentialListMappingList.model_validate(
            await self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def create(
        self,
        *,
        credential_list_sid: str,
        idempotency_key: str | None = None,
    ) -> SipDomainMapping:
        body = CreateSipCredentialListMappingRequest(
            credential_list_sid=credential_list_sid
        ).to_form()
        return SipDomainMapping.model_validate(
            await self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def fetch(self, mapping_sid: str) -> SipDomainMapping:
        return SipDomainMapping.model_validate(
            await self._t.request("GET", self._root(mapping_sid))
        )

    async def delete(self, mapping_sid: str) -> None:
        await self._t.request("DELETE", self._root(mapping_sid))


class _AsyncSipDomainIpAccessControlListMappingsResource(AsyncResource):
    def __init__(
        self,
        transport: AsyncTransport | _ScopedTransport,
        domain_sid: str,
        *,
        auth_segment: str | None = None,
    ) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid
        self._auth_segment = auth_segment

    def _root(self, *tail: str) -> str:
        if self._auth_segment:
            return self._path(
                "SIP",
                "Domains",
                self._domain_sid,
                "Auth",
                self._auth_segment,
                "IpAccessControlListMappings",
                *tail,
            )
        return self._path("SIP", "Domains", self._domain_sid, "IpAccessControlListMappings", *tail)

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipIpAccessControlListMappingList:
        return SipIpAccessControlListMappingList.model_validate(
            await self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def create(
        self,
        *,
        ip_access_control_list_sid: str,
        idempotency_key: str | None = None,
    ) -> SipDomainMapping:
        body = CreateSipIpAccessControlListMappingRequest(
            ip_access_control_list_sid=ip_access_control_list_sid
        ).to_form()
        return SipDomainMapping.model_validate(
            await self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def fetch(self, mapping_sid: str) -> SipDomainMapping:
        return SipDomainMapping.model_validate(
            await self._t.request("GET", self._root(mapping_sid))
        )

    async def delete(self, mapping_sid: str) -> None:
        await self._t.request("DELETE", self._root(mapping_sid))


class _AsyncSipDomainAuthCallsResource:
    def __init__(self, transport: AsyncTransport | _ScopedTransport) -> None:
        self._t = transport

    def credential_list_mappings(
        self, domain_sid: str
    ) -> _AsyncSipDomainCredentialListMappingsResource:
        return _AsyncSipDomainCredentialListMappingsResource(
            self._t, domain_sid, auth_segment="Calls"
        )

    def ip_access_control_list_mappings(
        self, domain_sid: str
    ) -> _AsyncSipDomainIpAccessControlListMappingsResource:
        return _AsyncSipDomainIpAccessControlListMappingsResource(
            self._t, domain_sid, auth_segment="Calls"
        )


class _AsyncSipDomainAuthRegistrationsResource:
    def __init__(self, transport: AsyncTransport | _ScopedTransport) -> None:
        self._t = transport

    def credential_list_mappings(
        self, domain_sid: str
    ) -> _AsyncSipDomainCredentialListMappingsResource:
        return _AsyncSipDomainCredentialListMappingsResource(
            self._t, domain_sid, auth_segment="Registrations"
        )


class _AsyncSipDomainAuthResource:
    def __init__(self, transport: AsyncTransport | _ScopedTransport) -> None:
        self.calls = _AsyncSipDomainAuthCallsResource(transport)
        self.registrations = _AsyncSipDomainAuthRegistrationsResource(transport)


class _SipDomainRecordingAsyncResource(AsyncResource):
    def __init__(self, transport: AsyncTransport | _ScopedTransport, domain_sid: str) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid

    def _root(self) -> str:
        return self._path("SIP", "Domains", self._domain_sid, "Recording")

    async def fetch(self) -> SipDomainRecording:
        return SipDomainRecording.model_validate(await self._t.request("GET", self._root()))

    async def update(
        self,
        *,
        mode: SipDomainRecordingMode | None = None,
        trim: SipDomainRecordingTrim | None = None,
    ) -> SipDomainRecording:
        body = UpdateSipDomainRecordingRequest(mode=mode, trim=trim).to_form()
        return SipDomainRecording.model_validate(
            await self._t.request("POST", self._root(), data=body)
        )


class _SipDomainMessageWaitingAsyncResource(AsyncResource):
    """Voicemail message-waiting counts for one SIP Domain user (async)."""

    def __init__(
        self, transport: AsyncTransport | _ScopedTransport, domain_sid: str, username: str
    ) -> None:
        super().__init__(transport)
        self._domain_sid = domain_sid
        self._username = username

    def _root(self) -> str:
        return self._path("SIP", "Domains", self._domain_sid, "MessageWaiting", self._username)

    async def fetch(self) -> SipMessageWaiting:
        return SipMessageWaiting.model_validate(await self._t.request("GET", self._root()))

    async def update(
        self,
        *,
        new_messages: int | None = None,
        old_messages: int | None = None,
    ) -> SipMessageWaiting:
        body = UpdateSipMessageWaitingRequest(
            new_messages=new_messages, old_messages=old_messages
        ).to_form()
        return SipMessageWaiting.model_validate(
            await self._t.request("POST", self._root(), data=body)
        )

    async def delete(self) -> None:
        await self._t.request("DELETE", self._root())


class SipDomainsAsyncResource(AsyncResource):
    def __init__(self, transport: AsyncTransport | _ScopedTransport) -> None:
        super().__init__(transport)
        self.auth = _AsyncSipDomainAuthResource(transport)

    def recording(self, domain_sid: str) -> _SipDomainRecordingAsyncResource:
        return _SipDomainRecordingAsyncResource(self._t, domain_sid)

    def message_waiting(
        self, domain_sid: str, username: str
    ) -> _SipDomainMessageWaitingAsyncResource:
        return _SipDomainMessageWaitingAsyncResource(self._t, domain_sid, username)

    async def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipDomainList:
        return SipDomainList.model_validate(
            await self._t.request(
                "GET",
                self._path("SIP", "Domains"),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    async def create(
        self,
        *,
        domain_name: str,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        voice_status_callback_url: str | None = None,
        voice_status_callback_method: HttpMethod | None = None,
        sip_registration: bool | None = None,
        secure: bool | None = None,
        emergency_calling_enabled: bool | None = None,
        byoc_trunk_sid: str | None = None,
        emergency_caller_sid: str | None = None,
        transfer_caller_id: SipDomainTransferCallerId | None = None,
        transfer_mode: SipDomainTransferMode | None = None,
        idempotency_key: str | None = None,
    ) -> SipDomain:
        return SipDomain.model_validate(
            await self._t.request(
                "POST",
                self._path("SIP", "Domains"),
                data=_create_domain_form(
                    domain_name=domain_name,
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    voice_status_callback_url=voice_status_callback_url,
                    voice_status_callback_method=voice_status_callback_method,
                    sip_registration=sip_registration,
                    secure=secure,
                    emergency_calling_enabled=emergency_calling_enabled,
                    byoc_trunk_sid=byoc_trunk_sid,
                    emergency_caller_sid=emergency_caller_sid,
                    transfer_caller_id=transfer_caller_id,
                    transfer_mode=transfer_mode,
                ),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def iter(
        self,
        *,
        friendly_name: str | None = None,
        page_size: int | None = None,
    ) -> AsyncIterator[SipDomain]:
        """Lazily yield SIP domains, following ``next_page_uri`` page by page.

        One request per page, issued as the iterator is consumed; stopping early
        issues no further requests.
        """
        first = await self.list(friendly_name=friendly_name, page_size=page_size)
        async for item in self._paginate(first):
            yield item

    async def fetch(self, domain_sid: str) -> SipDomain:
        return SipDomain.model_validate(
            await self._t.request("GET", self._path("SIP", "Domains", domain_sid))
        )

    async def update(
        self,
        domain_sid: str,
        *,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        voice_status_callback_url: str | None = None,
        voice_status_callback_method: HttpMethod | None = None,
        sip_registration: bool | None = None,
        secure: bool | None = None,
        emergency_calling_enabled: bool | None = None,
        byoc_trunk_sid: str | None = None,
        emergency_caller_sid: str | None = None,
        transfer_caller_id: SipDomainTransferCallerId | None = None,
        transfer_mode: SipDomainTransferMode | None = None,
        idempotency_key: str | None = None,
    ) -> SipDomain:
        return SipDomain.model_validate(
            await self._t.request(
                "POST",
                self._path("SIP", "Domains", domain_sid),
                data=_update_domain_form(
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    voice_status_callback_url=voice_status_callback_url,
                    voice_status_callback_method=voice_status_callback_method,
                    sip_registration=sip_registration,
                    secure=secure,
                    emergency_calling_enabled=emergency_calling_enabled,
                    byoc_trunk_sid=byoc_trunk_sid,
                    emergency_caller_sid=emergency_caller_sid,
                    transfer_caller_id=transfer_caller_id,
                    transfer_mode=transfer_mode,
                ),
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, domain_sid: str) -> None:
        await self._t.request("DELETE", self._path("SIP", "Domains", domain_sid))

    def credential_list_mappings(
        self, domain_sid: str
    ) -> _AsyncSipDomainCredentialListMappingsResource:
        return _AsyncSipDomainCredentialListMappingsResource(self._t, domain_sid)

    def ip_access_control_list_mappings(
        self, domain_sid: str
    ) -> _AsyncSipDomainIpAccessControlListMappingsResource:
        return _AsyncSipDomainIpAccessControlListMappingsResource(self._t, domain_sid)


class _AsyncSipCredentialsResource(AsyncResource):
    def __init__(
        self, transport: AsyncTransport | _ScopedTransport, credential_list_sid: str
    ) -> None:
        super().__init__(transport)
        self._cl_sid = credential_list_sid

    def _root(self, *tail: str) -> str:
        return self._path("SIP", "CredentialLists", self._cl_sid, "Credentials", *tail)

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipCredentialListPage:
        return SipCredentialListPage.model_validate(
            await self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def create(
        self,
        *,
        username: str,
        password: str,
        idempotency_key: str | None = None,
    ) -> SipCredential:
        body = CreateSipCredentialRequest(username=username, password=password).to_form()
        return SipCredential.model_validate(
            await self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def fetch(self, credential_sid: str) -> SipCredential:
        return SipCredential.model_validate(
            await self._t.request("GET", self._root(credential_sid))
        )

    async def update(
        self,
        credential_sid: str,
        *,
        password: str,
        idempotency_key: str | None = None,
    ) -> SipCredential:
        body = UpdateSipCredentialRequest(password=password).to_form()
        return SipCredential.model_validate(
            await self._t.request(
                "POST",
                self._root(credential_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, credential_sid: str) -> None:
        await self._t.request("DELETE", self._root(credential_sid))

    async def provision_code(
        self,
        credential_sid: str,
        *,
        domain: str,
        idempotency_key: str | None = None,
    ) -> SipProvisionCode:
        """Mint a single-use 30-day activation code for a SIP device."""
        body = CreateSipProvisionCodeRequest(domain=domain).to_form()
        return SipProvisionCode.model_validate(
            await self._t.request(
                "POST",
                self._root(credential_sid, "ProvisionCodes"),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete_provision_code(self, credential_sid: str, provision_code_sid: str) -> None:
        """Revoke a device provisioning activation code."""
        await self._t.request(
            "DELETE", self._root(credential_sid, "ProvisionCodes", provision_code_sid)
        )


class SipCredentialListsAsyncResource(AsyncResource):
    async def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipCredentialListList:
        return SipCredentialListList.model_validate(
            await self._t.request(
                "GET",
                self._path("SIP", "CredentialLists"),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    async def create(
        self,
        *,
        friendly_name: str,
        idempotency_key: str | None = None,
    ) -> SipCredentialList:
        body = CreateSipCredentialListRequest(friendly_name=friendly_name).to_form()
        return SipCredentialList.model_validate(
            await self._t.request(
                "POST",
                self._path("SIP", "CredentialLists"),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def fetch(self, credential_list_sid: str) -> SipCredentialList:
        return SipCredentialList.model_validate(
            await self._t.request("GET", self._path("SIP", "CredentialLists", credential_list_sid))
        )

    async def update(
        self,
        credential_list_sid: str,
        *,
        friendly_name: str | None = None,
        idempotency_key: str | None = None,
    ) -> SipCredentialList:
        body = UpdateSipCredentialListRequest(friendly_name=friendly_name).to_form()
        return SipCredentialList.model_validate(
            await self._t.request(
                "POST",
                self._path("SIP", "CredentialLists", credential_list_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, credential_list_sid: str) -> None:
        await self._t.request("DELETE", self._path("SIP", "CredentialLists", credential_list_sid))

    def credentials(self, credential_list_sid: str) -> _AsyncSipCredentialsResource:
        return _AsyncSipCredentialsResource(self._t, credential_list_sid)


class _AsyncSipIpAddressesResource(AsyncResource):
    def __init__(self, transport: AsyncTransport | _ScopedTransport, ipacl_sid: str) -> None:
        super().__init__(transport)
        self._ipacl_sid = ipacl_sid

    def _root(self, *tail: str) -> str:
        return self._path("SIP", "IpAccessControlLists", self._ipacl_sid, "IpAddresses", *tail)

    async def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipIpAddressList:
        return SipIpAddressList.model_validate(
            await self._t.request(
                "GET",
                self._root(),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    async def create(
        self,
        *,
        friendly_name: str,
        ip_address: str,
        cidr_prefix_length: int | None = None,
        idempotency_key: str | None = None,
    ) -> SipIpAddress:
        body = CreateSipIpAddressRequest(
            friendly_name=friendly_name,
            ip_address=ip_address,
            cidr_prefix_length=cidr_prefix_length,
        ).to_form()
        return SipIpAddress.model_validate(
            await self._t.request(
                "POST",
                self._root(),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def fetch(self, ip_address_sid: str) -> SipIpAddress:
        return SipIpAddress.model_validate(await self._t.request("GET", self._root(ip_address_sid)))

    async def update(
        self,
        ip_address_sid: str,
        *,
        friendly_name: str | None = None,
        ip_address: str | None = None,
        cidr_prefix_length: int | None = None,
        idempotency_key: str | None = None,
    ) -> SipIpAddress:
        body = UpdateSipIpAddressRequest(
            friendly_name=friendly_name,
            ip_address=ip_address,
            cidr_prefix_length=cidr_prefix_length,
        ).to_form()
        return SipIpAddress.model_validate(
            await self._t.request(
                "POST",
                self._root(ip_address_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, ip_address_sid: str) -> None:
        await self._t.request("DELETE", self._root(ip_address_sid))


class SipIpAccessControlListsAsyncResource(AsyncResource):
    async def list(
        self,
        *,
        friendly_name: str | None = None,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipIpAccessControlListList:
        return SipIpAccessControlListList.model_validate(
            await self._t.request(
                "GET",
                self._path("SIP", "IpAccessControlLists"),
                params={
                    "FriendlyName": friendly_name,
                    **_page_params(page=page, page_size=page_size, page_token=page_token),
                },
            )
        )

    async def create(
        self,
        *,
        friendly_name: str,
        idempotency_key: str | None = None,
    ) -> SipIpAccessControlList:
        body = CreateSipIpAccessControlListRequest(friendly_name=friendly_name).to_form()
        return SipIpAccessControlList.model_validate(
            await self._t.request(
                "POST",
                self._path("SIP", "IpAccessControlLists"),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def fetch(self, ipacl_sid: str) -> SipIpAccessControlList:
        return SipIpAccessControlList.model_validate(
            await self._t.request("GET", self._path("SIP", "IpAccessControlLists", ipacl_sid))
        )

    async def update(
        self,
        ipacl_sid: str,
        *,
        friendly_name: str | None = None,
        idempotency_key: str | None = None,
    ) -> SipIpAccessControlList:
        body = UpdateSipIpAccessControlListRequest(friendly_name=friendly_name).to_form()
        return SipIpAccessControlList.model_validate(
            await self._t.request(
                "POST",
                self._path("SIP", "IpAccessControlLists", ipacl_sid),
                data=body,
                headers=idempotency_headers(idempotency_key),
            )
        )

    async def delete(self, ipacl_sid: str) -> None:
        await self._t.request("DELETE", self._path("SIP", "IpAccessControlLists", ipacl_sid))

    def ip_addresses(self, ipacl_sid: str) -> _AsyncSipIpAddressesResource:
        return _AsyncSipIpAddressesResource(self._t, ipacl_sid)


class SipRegistrationsAsyncResource(AsyncResource):
    """Async counterpart to :class:`SipRegistrationsResource`."""

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> SipRegistrationList:
        return SipRegistrationList.model_validate(
            await self._t.request(
                "GET",
                self._path("SIP", "Registrations"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def iter(self, *, page_size: int | None = None) -> AsyncIterator[SipRegistration]:
        """Lazily yield registrations, following ``next_page_uri`` page by page."""
        async for item in self._paginate(await self.list(page_size=page_size)):
            yield item


class SipAsyncResource:
    def __init__(self, transport: AsyncTransport | _ScopedTransport) -> None:
        self.domains = SipDomainsAsyncResource(transport)
        self.credential_lists = SipCredentialListsAsyncResource(transport)
        self.ip_access_control_lists = SipIpAccessControlListsAsyncResource(transport)
        self.registrations = SipRegistrationsAsyncResource(transport)
