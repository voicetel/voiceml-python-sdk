"""``/v1/*`` REST surface — Twilio-compatible Voice v1.

Eight sub-resources live under ``client.voice_v1``:

- ``client.voice_v1.byoc_trunks.*`` — :class:`VoiceV1ByocTrunksResource`
- ``client.voice_v1.connection_policies.*`` — :class:`VoiceV1ConnectionPoliciesResource`,
  with per-policy ``client.voice_v1.connection_policies.targets(sid).*``
- ``client.voice_v1.settings.*`` — :class:`VoiceV1SettingsResource`
- ``client.voice_v1.dialing_permissions.*`` — DialingPermissions countries and bulk updates
- ``client.voice_v1.source_ip_mappings.*` — :class:`VoiceV1SourceIpMappingsResource`
- ``client.voice_v1.ip_records.*`` — :class:`VoiceV1IpRecordsResource`
- ``client.voice_v1.archived_calls.*`` — :class:`VoiceV1ArchivedCallResource`
  (also available as ``client.voice_v1.archives``)
- ``client.voice_v1.export_days.*`` — :class:`VoiceV1ExportDaysResource`

These paths sit at ``/v1/`` (no ``/2010-04-01/Accounts/{Sid}/`` prefix);
the account is resolved from HTTP Basic auth, so the resource classes
use bare path strings rather than the :meth:`Resource._path` helper that
prepends the AccountSid namespace.
"""

from __future__ import annotations

from .._http import AsyncTransport, Transport
from ..models import (
    CreateVoiceV1ByocTrunkRequest,
    CreateVoiceV1ConnectionPolicyRequest,
    CreateVoiceV1ConnectionPolicyTargetRequest,
    CreateVoiceV1DialingPermissionsBulkCountryUpdateRequest,
    CreateVoiceV1IpRecordRequest,
    CreateVoiceV1SourceIpMappingRequest,
    ExportArchive,
    UpdateVoiceV1ByocTrunkRequest,
    UpdateVoiceV1ConnectionPolicyRequest,
    UpdateVoiceV1ConnectionPolicyTargetRequest,
    UpdateVoiceV1DialingPermissionsSettingsRequest,
    UpdateVoiceV1IpRecordRequest,
    UpdateVoiceV1SourceIpMappingRequest,
    VoiceV1ByocTrunk,
    VoiceV1ByocTrunkList,
    VoiceV1ConnectionPolicy,
    VoiceV1ConnectionPolicyList,
    VoiceV1ConnectionPolicyTarget,
    VoiceV1ConnectionPolicyTargetList,
    VoiceV1DialingPermissionsCountry,
    VoiceV1DialingPermissionsCountryBulkUpdate,
    VoiceV1DialingPermissionsCountryList,
    VoiceV1DialingPermissionsHrsPrefixList,
    VoiceV1DialingPermissionsSettings,
    VoiceV1ExportDayList,
    VoiceV1IpRecord,
    VoiceV1IpRecordList,
    VoiceV1SourceIpMapping,
    VoiceV1SourceIpMappingList,
)
from ..models.calls import HttpMethod
from ._base import path


def _page_params(
    *, page: int | None, page_size: int | None, page_token: str | None
) -> dict[str, object]:
    return {"Page": page, "PageSize": page_size, "PageToken": page_token}


def _country_list_params(
    *,
    iso_code: str | None,
    continent: str | None,
    country_code: str | None,
    low_risk_numbers_enabled: str | None,
    high_risk_special_numbers_enabled: str | None,
    high_risk_tollfraud_numbers_enabled: str | None,
    page_size: int | None,
    page: int | None,
    page_token: str | None,
) -> dict[str, object]:
    return {
        "IsoCode": iso_code,
        "Continent": continent,
        "CountryCode": country_code,
        "LowRiskNumbersEnabled": low_risk_numbers_enabled,
        "HighRiskSpecialNumbersEnabled": high_risk_special_numbers_enabled,
        "HighRiskTollfraudNumbersEnabled": high_risk_tollfraud_numbers_enabled,
        "PageSize": page_size,
        "Page": page,
        "PageToken": page_token,
    }


def _prefix_list_params(
    *, page_size: int | None, page: int | None, page_token: str | None
) -> dict[str, object]:
    return {"PageSize": page_size, "Page": page, "PageToken": page_token}


# ===========================================================================
# Sync resources
# ===========================================================================


class VoiceV1IpRecordsResource:
    """Operations on ``/v1/IpRecords`` (sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def create(
        self,
        *,
        ip_address: str,
        friendly_name: str | None = None,
        cidr_prefix_length: int | None = None,
    ) -> VoiceV1IpRecord:
        body = CreateVoiceV1IpRecordRequest(
            ip_address=ip_address,
            friendly_name=friendly_name,
            cidr_prefix_length=cidr_prefix_length,
        ).to_form()
        return VoiceV1IpRecord.model_validate(
            self._t.request("POST", path("v1", "IpRecords"), data=body)
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1IpRecordList:
        return VoiceV1IpRecordList.model_validate(
            self._t.request(
                "GET",
                path("v1", "IpRecords"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def fetch(self, sid: str) -> VoiceV1IpRecord:
        return VoiceV1IpRecord.model_validate(self._t.request("GET", path("v1", "IpRecords", sid)))

    def update(self, sid: str, *, friendly_name: str | None = None) -> VoiceV1IpRecord:
        body = UpdateVoiceV1IpRecordRequest(friendly_name=friendly_name).to_form()
        return VoiceV1IpRecord.model_validate(
            self._t.request("POST", path("v1", "IpRecords", sid), data=body)
        )

    def delete(self, sid: str) -> None:
        self._t.request("DELETE", path("v1", "IpRecords", sid))


class VoiceV1SourceIpMappingsResource:
    """Operations on ``/v1/SourceIpMappings`` (sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def create(self, *, ip_record_sid: str, sip_domain_sid: str) -> VoiceV1SourceIpMapping:
        body = CreateVoiceV1SourceIpMappingRequest(
            ip_record_sid=ip_record_sid, sip_domain_sid=sip_domain_sid
        ).to_form()
        return VoiceV1SourceIpMapping.model_validate(
            self._t.request("POST", path("v1", "SourceIpMappings"), data=body)
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1SourceIpMappingList:
        return VoiceV1SourceIpMappingList.model_validate(
            self._t.request(
                "GET",
                path("v1", "SourceIpMappings"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def fetch(self, sid: str) -> VoiceV1SourceIpMapping:
        return VoiceV1SourceIpMapping.model_validate(
            self._t.request("GET", path("v1", "SourceIpMappings", sid))
        )

    def update(self, sid: str, *, sip_domain_sid: str) -> VoiceV1SourceIpMapping:
        body = UpdateVoiceV1SourceIpMappingRequest(sip_domain_sid=sip_domain_sid).to_form()
        return VoiceV1SourceIpMapping.model_validate(
            self._t.request("POST", path("v1", "SourceIpMappings", sid), data=body)
        )

    def delete(self, sid: str) -> None:
        self._t.request("DELETE", path("v1", "SourceIpMappings", sid))


def _byoc_trunk_create_form(
    **kwargs: object,
) -> dict[str, object]:
    return CreateVoiceV1ByocTrunkRequest(
        friendly_name=kwargs.get("friendly_name"),
        voice_url=kwargs.get("voice_url"),
        voice_method=kwargs.get("voice_method"),
        voice_fallback_url=kwargs.get("voice_fallback_url"),
        voice_fallback_method=kwargs.get("voice_fallback_method"),
        status_callback_url=kwargs.get("status_callback_url"),
        status_callback_method=kwargs.get("status_callback_method"),
        cnam_lookup_enabled=kwargs.get("cnam_lookup_enabled"),
        connection_policy_sid=kwargs.get("connection_policy_sid"),
        from_domain_sid=kwargs.get("from_domain_sid"),
    ).to_form()


def _byoc_trunk_update_form(
    **kwargs: object,
) -> dict[str, object]:
    return UpdateVoiceV1ByocTrunkRequest(
        friendly_name=kwargs.get("friendly_name"),
        voice_url=kwargs.get("voice_url"),
        voice_method=kwargs.get("voice_method"),
        voice_fallback_url=kwargs.get("voice_fallback_url"),
        voice_fallback_method=kwargs.get("voice_fallback_method"),
        status_callback_url=kwargs.get("status_callback_url"),
        status_callback_method=kwargs.get("status_callback_method"),
        cnam_lookup_enabled=kwargs.get("cnam_lookup_enabled"),
        connection_policy_sid=kwargs.get("connection_policy_sid"),
        from_domain_sid=kwargs.get("from_domain_sid"),
    ).to_form()


class VoiceV1ByocTrunksResource:
    """Operations on ``/v1/ByocTrunks`` (sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def create(
        self,
        *,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        status_callback_url: str | None = None,
        status_callback_method: HttpMethod | None = None,
        cnam_lookup_enabled: bool | None = None,
        connection_policy_sid: str | None = None,
        from_domain_sid: str | None = None,
    ) -> VoiceV1ByocTrunk:
        return VoiceV1ByocTrunk.model_validate(
            self._t.request(
                "POST",
                path("v1", "ByocTrunks"),
                data=_byoc_trunk_create_form(
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    status_callback_url=status_callback_url,
                    status_callback_method=status_callback_method,
                    cnam_lookup_enabled=cnam_lookup_enabled,
                    connection_policy_sid=connection_policy_sid,
                    from_domain_sid=from_domain_sid,
                ),
            )
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1ByocTrunkList:
        return VoiceV1ByocTrunkList.model_validate(
            self._t.request(
                "GET",
                path("v1", "ByocTrunks"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def fetch(self, sid: str) -> VoiceV1ByocTrunk:
        return VoiceV1ByocTrunk.model_validate(
            self._t.request("GET", path("v1", "ByocTrunks", sid))
        )

    def update(
        self,
        sid: str,
        *,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        status_callback_url: str | None = None,
        status_callback_method: HttpMethod | None = None,
        cnam_lookup_enabled: bool | None = None,
        connection_policy_sid: str | None = None,
        from_domain_sid: str | None = None,
    ) -> VoiceV1ByocTrunk:
        return VoiceV1ByocTrunk.model_validate(
            self._t.request(
                "POST",
                path("v1", "ByocTrunks", sid),
                data=_byoc_trunk_update_form(
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    status_callback_url=status_callback_url,
                    status_callback_method=status_callback_method,
                    cnam_lookup_enabled=cnam_lookup_enabled,
                    connection_policy_sid=connection_policy_sid,
                    from_domain_sid=from_domain_sid,
                ),
            )
        )

    def delete(self, sid: str) -> None:
        self._t.request("DELETE", path("v1", "ByocTrunks", sid))


class _VoiceV1ConnectionPolicyTargetsResource:
    """Per-policy ``/v1/ConnectionPolicies/{Sid}/Targets`` operations (sync)."""

    def __init__(self, transport: Transport, connection_policy_sid: str) -> None:
        self._t = transport
        self._policy_sid = connection_policy_sid

    def _root(self, *tail: str) -> str:
        parts = ["v1", "ConnectionPolicies", self._policy_sid, "Targets", *tail]
        return path(*parts)

    def create(
        self,
        *,
        target: str,
        friendly_name: str | None = None,
        priority: int | None = None,
        weight: int | None = None,
        enabled: bool | None = None,
    ) -> VoiceV1ConnectionPolicyTarget:
        body = CreateVoiceV1ConnectionPolicyTargetRequest(
            target=target,
            friendly_name=friendly_name,
            priority=priority,
            weight=weight,
            enabled=enabled,
        ).to_form()
        return VoiceV1ConnectionPolicyTarget.model_validate(
            self._t.request("POST", self._root(), data=body)
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1ConnectionPolicyTargetList:
        return VoiceV1ConnectionPolicyTargetList.model_validate(
            self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def fetch(self, sid: str) -> VoiceV1ConnectionPolicyTarget:
        return VoiceV1ConnectionPolicyTarget.model_validate(self._t.request("GET", self._root(sid)))

    def update(
        self,
        sid: str,
        *,
        friendly_name: str | None = None,
        target: str | None = None,
        priority: int | None = None,
        weight: int | None = None,
        enabled: bool | None = None,
    ) -> VoiceV1ConnectionPolicyTarget:
        body = UpdateVoiceV1ConnectionPolicyTargetRequest(
            friendly_name=friendly_name,
            target=target,
            priority=priority,
            weight=weight,
            enabled=enabled,
        ).to_form()
        return VoiceV1ConnectionPolicyTarget.model_validate(
            self._t.request("POST", self._root(sid), data=body)
        )

    def delete(self, sid: str) -> None:
        self._t.request("DELETE", self._root(sid))


class VoiceV1ConnectionPoliciesResource:
    """Operations on ``/v1/ConnectionPolicies`` (sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def create(self, *, friendly_name: str | None = None) -> VoiceV1ConnectionPolicy:
        body = CreateVoiceV1ConnectionPolicyRequest(friendly_name=friendly_name).to_form()
        return VoiceV1ConnectionPolicy.model_validate(
            self._t.request("POST", path("v1", "ConnectionPolicies"), data=body)
        )

    def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1ConnectionPolicyList:
        return VoiceV1ConnectionPolicyList.model_validate(
            self._t.request(
                "GET",
                path("v1", "ConnectionPolicies"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    def fetch(self, sid: str) -> VoiceV1ConnectionPolicy:
        return VoiceV1ConnectionPolicy.model_validate(
            self._t.request("GET", path("v1", "ConnectionPolicies", sid))
        )

    def update(self, sid: str, *, friendly_name: str | None = None) -> VoiceV1ConnectionPolicy:
        body = UpdateVoiceV1ConnectionPolicyRequest(friendly_name=friendly_name).to_form()
        return VoiceV1ConnectionPolicy.model_validate(
            self._t.request("POST", path("v1", "ConnectionPolicies", sid), data=body)
        )

    def delete(self, sid: str) -> None:
        self._t.request("DELETE", path("v1", "ConnectionPolicies", sid))

    def targets(self, connection_policy_sid: str) -> _VoiceV1ConnectionPolicyTargetsResource:
        """Sub-resource for the policy's :class:`VoiceV1ConnectionPolicyTarget` rows."""
        return _VoiceV1ConnectionPolicyTargetsResource(self._t, connection_policy_sid)


class VoiceV1SettingsResource:
    """Operations on ``/v1/Settings`` (DialingPermissions; sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def fetch(self) -> VoiceV1DialingPermissionsSettings:
        return VoiceV1DialingPermissionsSettings.model_validate(
            self._t.request("GET", path("v1", "Settings"))
        )

    def update(
        self, *, dialing_permissions_inheritance: bool | None = None
    ) -> VoiceV1DialingPermissionsSettings:
        body = UpdateVoiceV1DialingPermissionsSettingsRequest(
            dialing_permissions_inheritance=dialing_permissions_inheritance
        ).to_form()
        return VoiceV1DialingPermissionsSettings.model_validate(
            self._t.request("POST", path("v1", "Settings"), data=body)
        )


class _VoiceV1DialingPermissionsHrsPrefixesResource:
    def __init__(self, transport: Transport, iso_code: str) -> None:
        self._t = transport
        self._iso_code = iso_code

    def _root(self) -> str:
        return path(
            "v1",
            "DialingPermissions",
            "Countries",
            self._iso_code,
            "HighRiskSpecialPrefixes",
        )

    def list(
        self,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1DialingPermissionsHrsPrefixList:
        return VoiceV1DialingPermissionsHrsPrefixList.model_validate(
            self._t.request(
                "GET",
                self._root(),
                params=_prefix_list_params(page_size=page_size, page=page, page_token=page_token),
            )
        )


class VoiceV1DialingPermissionsCountriesResource:
    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def list(
        self,
        *,
        iso_code: str | None = None,
        continent: str | None = None,
        country_code: str | None = None,
        low_risk_numbers_enabled: str | None = None,
        high_risk_special_numbers_enabled: str | None = None,
        high_risk_tollfraud_numbers_enabled: str | None = None,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1DialingPermissionsCountryList:
        return VoiceV1DialingPermissionsCountryList.model_validate(
            self._t.request(
                "GET",
                path("v1", "DialingPermissions", "Countries"),
                params=_country_list_params(
                    iso_code=iso_code,
                    continent=continent,
                    country_code=country_code,
                    low_risk_numbers_enabled=low_risk_numbers_enabled,
                    high_risk_special_numbers_enabled=high_risk_special_numbers_enabled,
                    high_risk_tollfraud_numbers_enabled=high_risk_tollfraud_numbers_enabled,
                    page_size=page_size,
                    page=page,
                    page_token=page_token,
                ),
            )
        )

    def fetch(self, iso_code: str) -> VoiceV1DialingPermissionsCountry:
        return VoiceV1DialingPermissionsCountry.model_validate(
            self._t.request("GET", path("v1", "DialingPermissions", "Countries", iso_code))
        )

    def high_risk_special_prefixes(
        self, iso_code: str
    ) -> _VoiceV1DialingPermissionsHrsPrefixesResource:
        return _VoiceV1DialingPermissionsHrsPrefixesResource(self._t, iso_code)


class VoiceV1DialingPermissionsBulkCountryUpdatesResource:
    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def create(self, *, update_request: str) -> VoiceV1DialingPermissionsCountryBulkUpdate:
        body = CreateVoiceV1DialingPermissionsBulkCountryUpdateRequest(
            update_request=update_request
        ).to_form()
        return VoiceV1DialingPermissionsCountryBulkUpdate.model_validate(
            self._t.request(
                "POST",
                path("v1", "DialingPermissions", "BulkCountryUpdates"),
                data=body,
            )
        )


class VoiceV1DialingPermissionsResource:
    """Holder for sync DialingPermissions resources."""

    def __init__(self, transport: Transport) -> None:
        self.bulk_country_updates = VoiceV1DialingPermissionsBulkCountryUpdatesResource(transport)
        self.countries = VoiceV1DialingPermissionsCountriesResource(transport)


class VoiceV1ExportDaysResource:
    """Calls Day export operations under ``/v1/Exports/Calls/Days`` (sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def list(self) -> VoiceV1ExportDayList:
        """List the account's exported Calls Day objects."""
        return VoiceV1ExportDayList.model_validate(
            self._t.request("GET", path("v1", "Exports", "Calls", "Days"))
        )

    def fetch(self, day: str) -> ExportArchive:
        """Download one Calls Day file, following its presigned redirect."""
        result = self._t.fetch_bytes(path("v1", "Exports", "Calls", "Days", day))
        return ExportArchive(
            date=day,
            content=result.content,
            content_type=result.headers.get("content-type", "application/octet-stream"),
        )


class VoiceV1ArchivedCallResource:
    """Archived-call operations under ``/v1/Archives`` (sync)."""

    def __init__(self, transport: Transport) -> None:
        self._t = transport

    def delete(self, date: str, sid: str) -> None:
        """Delete a call from Bulk Export without deleting the live Voice API call."""
        self._t.request("DELETE", path("v1", "Archives", date, "Calls", sid))


class VoiceV1Resource:
    """Holder for ``client.voice_v1.*`` sub-resources (sync)."""

    def __init__(self, transport: Transport) -> None:
        self.byoc_trunks = VoiceV1ByocTrunksResource(transport)
        self.connection_policies = VoiceV1ConnectionPoliciesResource(transport)
        self.dialing_permissions = VoiceV1DialingPermissionsResource(transport)
        self.settings = VoiceV1SettingsResource(transport)
        self.source_ip_mappings = VoiceV1SourceIpMappingsResource(transport)
        self.ip_records = VoiceV1IpRecordsResource(transport)
        self.export_days = VoiceV1ExportDaysResource(transport)
        self.archived_calls = VoiceV1ArchivedCallResource(transport)
        # The operationId namespace uses ``archives``; keep that spelling as an alias.
        self.archives = self.archived_calls


# ===========================================================================
# Async counterparts
# ===========================================================================


class VoiceV1IpRecordsAsyncResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(
        self,
        *,
        ip_address: str,
        friendly_name: str | None = None,
        cidr_prefix_length: int | None = None,
    ) -> VoiceV1IpRecord:
        body = CreateVoiceV1IpRecordRequest(
            ip_address=ip_address,
            friendly_name=friendly_name,
            cidr_prefix_length=cidr_prefix_length,
        ).to_form()
        return VoiceV1IpRecord.model_validate(
            await self._t.request("POST", path("v1", "IpRecords"), data=body)
        )

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1IpRecordList:
        return VoiceV1IpRecordList.model_validate(
            await self._t.request(
                "GET",
                path("v1", "IpRecords"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def fetch(self, sid: str) -> VoiceV1IpRecord:
        return VoiceV1IpRecord.model_validate(
            await self._t.request("GET", path("v1", "IpRecords", sid))
        )

    async def update(self, sid: str, *, friendly_name: str | None = None) -> VoiceV1IpRecord:
        body = UpdateVoiceV1IpRecordRequest(friendly_name=friendly_name).to_form()
        return VoiceV1IpRecord.model_validate(
            await self._t.request("POST", path("v1", "IpRecords", sid), data=body)
        )

    async def delete(self, sid: str) -> None:
        await self._t.request("DELETE", path("v1", "IpRecords", sid))


class VoiceV1SourceIpMappingsAsyncResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(self, *, ip_record_sid: str, sip_domain_sid: str) -> VoiceV1SourceIpMapping:
        body = CreateVoiceV1SourceIpMappingRequest(
            ip_record_sid=ip_record_sid, sip_domain_sid=sip_domain_sid
        ).to_form()
        return VoiceV1SourceIpMapping.model_validate(
            await self._t.request("POST", path("v1", "SourceIpMappings"), data=body)
        )

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1SourceIpMappingList:
        return VoiceV1SourceIpMappingList.model_validate(
            await self._t.request(
                "GET",
                path("v1", "SourceIpMappings"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def fetch(self, sid: str) -> VoiceV1SourceIpMapping:
        return VoiceV1SourceIpMapping.model_validate(
            await self._t.request("GET", path("v1", "SourceIpMappings", sid))
        )

    async def update(self, sid: str, *, sip_domain_sid: str) -> VoiceV1SourceIpMapping:
        body = UpdateVoiceV1SourceIpMappingRequest(sip_domain_sid=sip_domain_sid).to_form()
        return VoiceV1SourceIpMapping.model_validate(
            await self._t.request("POST", path("v1", "SourceIpMappings", sid), data=body)
        )

    async def delete(self, sid: str) -> None:
        await self._t.request("DELETE", path("v1", "SourceIpMappings", sid))


class VoiceV1ByocTrunksAsyncResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(
        self,
        *,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        status_callback_url: str | None = None,
        status_callback_method: HttpMethod | None = None,
        cnam_lookup_enabled: bool | None = None,
        connection_policy_sid: str | None = None,
        from_domain_sid: str | None = None,
    ) -> VoiceV1ByocTrunk:
        return VoiceV1ByocTrunk.model_validate(
            await self._t.request(
                "POST",
                path("v1", "ByocTrunks"),
                data=_byoc_trunk_create_form(
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    status_callback_url=status_callback_url,
                    status_callback_method=status_callback_method,
                    cnam_lookup_enabled=cnam_lookup_enabled,
                    connection_policy_sid=connection_policy_sid,
                    from_domain_sid=from_domain_sid,
                ),
            )
        )

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1ByocTrunkList:
        return VoiceV1ByocTrunkList.model_validate(
            await self._t.request(
                "GET",
                path("v1", "ByocTrunks"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def fetch(self, sid: str) -> VoiceV1ByocTrunk:
        return VoiceV1ByocTrunk.model_validate(
            await self._t.request("GET", path("v1", "ByocTrunks", sid))
        )

    async def update(
        self,
        sid: str,
        *,
        friendly_name: str | None = None,
        voice_url: str | None = None,
        voice_method: HttpMethod | None = None,
        voice_fallback_url: str | None = None,
        voice_fallback_method: HttpMethod | None = None,
        status_callback_url: str | None = None,
        status_callback_method: HttpMethod | None = None,
        cnam_lookup_enabled: bool | None = None,
        connection_policy_sid: str | None = None,
        from_domain_sid: str | None = None,
    ) -> VoiceV1ByocTrunk:
        return VoiceV1ByocTrunk.model_validate(
            await self._t.request(
                "POST",
                path("v1", "ByocTrunks", sid),
                data=_byoc_trunk_update_form(
                    friendly_name=friendly_name,
                    voice_url=voice_url,
                    voice_method=voice_method,
                    voice_fallback_url=voice_fallback_url,
                    voice_fallback_method=voice_fallback_method,
                    status_callback_url=status_callback_url,
                    status_callback_method=status_callback_method,
                    cnam_lookup_enabled=cnam_lookup_enabled,
                    connection_policy_sid=connection_policy_sid,
                    from_domain_sid=from_domain_sid,
                ),
            )
        )

    async def delete(self, sid: str) -> None:
        await self._t.request("DELETE", path("v1", "ByocTrunks", sid))


class _VoiceV1ConnectionPolicyTargetsAsyncResource:
    def __init__(self, transport: AsyncTransport, connection_policy_sid: str) -> None:
        self._t = transport
        self._policy_sid = connection_policy_sid

    def _root(self, *tail: str) -> str:
        parts = ["v1", "ConnectionPolicies", self._policy_sid, "Targets", *tail]
        return path(*parts)

    async def create(
        self,
        *,
        target: str,
        friendly_name: str | None = None,
        priority: int | None = None,
        weight: int | None = None,
        enabled: bool | None = None,
    ) -> VoiceV1ConnectionPolicyTarget:
        body = CreateVoiceV1ConnectionPolicyTargetRequest(
            target=target,
            friendly_name=friendly_name,
            priority=priority,
            weight=weight,
            enabled=enabled,
        ).to_form()
        return VoiceV1ConnectionPolicyTarget.model_validate(
            await self._t.request("POST", self._root(), data=body)
        )

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1ConnectionPolicyTargetList:
        return VoiceV1ConnectionPolicyTargetList.model_validate(
            await self._t.request(
                "GET",
                self._root(),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def fetch(self, sid: str) -> VoiceV1ConnectionPolicyTarget:
        return VoiceV1ConnectionPolicyTarget.model_validate(
            await self._t.request("GET", self._root(sid))
        )

    async def update(
        self,
        sid: str,
        *,
        friendly_name: str | None = None,
        target: str | None = None,
        priority: int | None = None,
        weight: int | None = None,
        enabled: bool | None = None,
    ) -> VoiceV1ConnectionPolicyTarget:
        body = UpdateVoiceV1ConnectionPolicyTargetRequest(
            friendly_name=friendly_name,
            target=target,
            priority=priority,
            weight=weight,
            enabled=enabled,
        ).to_form()
        return VoiceV1ConnectionPolicyTarget.model_validate(
            await self._t.request("POST", self._root(sid), data=body)
        )

    async def delete(self, sid: str) -> None:
        await self._t.request("DELETE", self._root(sid))


class VoiceV1ConnectionPoliciesAsyncResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(self, *, friendly_name: str | None = None) -> VoiceV1ConnectionPolicy:
        body = CreateVoiceV1ConnectionPolicyRequest(friendly_name=friendly_name).to_form()
        return VoiceV1ConnectionPolicy.model_validate(
            await self._t.request("POST", path("v1", "ConnectionPolicies"), data=body)
        )

    async def list(
        self,
        *,
        page: int | None = None,
        page_size: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1ConnectionPolicyList:
        return VoiceV1ConnectionPolicyList.model_validate(
            await self._t.request(
                "GET",
                path("v1", "ConnectionPolicies"),
                params=_page_params(page=page, page_size=page_size, page_token=page_token),
            )
        )

    async def fetch(self, sid: str) -> VoiceV1ConnectionPolicy:
        return VoiceV1ConnectionPolicy.model_validate(
            await self._t.request("GET", path("v1", "ConnectionPolicies", sid))
        )

    async def update(
        self, sid: str, *, friendly_name: str | None = None
    ) -> VoiceV1ConnectionPolicy:
        body = UpdateVoiceV1ConnectionPolicyRequest(friendly_name=friendly_name).to_form()
        return VoiceV1ConnectionPolicy.model_validate(
            await self._t.request("POST", path("v1", "ConnectionPolicies", sid), data=body)
        )

    async def delete(self, sid: str) -> None:
        await self._t.request("DELETE", path("v1", "ConnectionPolicies", sid))

    def targets(self, connection_policy_sid: str) -> _VoiceV1ConnectionPolicyTargetsAsyncResource:
        return _VoiceV1ConnectionPolicyTargetsAsyncResource(self._t, connection_policy_sid)


class VoiceV1SettingsAsyncResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def fetch(self) -> VoiceV1DialingPermissionsSettings:
        return VoiceV1DialingPermissionsSettings.model_validate(
            await self._t.request("GET", path("v1", "Settings"))
        )

    async def update(
        self, *, dialing_permissions_inheritance: bool | None = None
    ) -> VoiceV1DialingPermissionsSettings:
        body = UpdateVoiceV1DialingPermissionsSettingsRequest(
            dialing_permissions_inheritance=dialing_permissions_inheritance
        ).to_form()
        return VoiceV1DialingPermissionsSettings.model_validate(
            await self._t.request("POST", path("v1", "Settings"), data=body)
        )


class _VoiceV1DialingPermissionsHrsPrefixesAsyncResource:
    def __init__(self, transport: AsyncTransport, iso_code: str) -> None:
        self._t = transport
        self._iso_code = iso_code

    def _root(self) -> str:
        return path(
            "v1",
            "DialingPermissions",
            "Countries",
            self._iso_code,
            "HighRiskSpecialPrefixes",
        )

    async def list(
        self,
        *,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1DialingPermissionsHrsPrefixList:
        return VoiceV1DialingPermissionsHrsPrefixList.model_validate(
            await self._t.request(
                "GET",
                self._root(),
                params=_prefix_list_params(page_size=page_size, page=page, page_token=page_token),
            )
        )


class VoiceV1DialingPermissionsCountriesAsyncResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def list(
        self,
        *,
        iso_code: str | None = None,
        continent: str | None = None,
        country_code: str | None = None,
        low_risk_numbers_enabled: str | None = None,
        high_risk_special_numbers_enabled: str | None = None,
        high_risk_tollfraud_numbers_enabled: str | None = None,
        page_size: int | None = None,
        page: int | None = None,
        page_token: str | None = None,
    ) -> VoiceV1DialingPermissionsCountryList:
        return VoiceV1DialingPermissionsCountryList.model_validate(
            await self._t.request(
                "GET",
                path("v1", "DialingPermissions", "Countries"),
                params=_country_list_params(
                    iso_code=iso_code,
                    continent=continent,
                    country_code=country_code,
                    low_risk_numbers_enabled=low_risk_numbers_enabled,
                    high_risk_special_numbers_enabled=high_risk_special_numbers_enabled,
                    high_risk_tollfraud_numbers_enabled=high_risk_tollfraud_numbers_enabled,
                    page_size=page_size,
                    page=page,
                    page_token=page_token,
                ),
            )
        )

    async def fetch(self, iso_code: str) -> VoiceV1DialingPermissionsCountry:
        return VoiceV1DialingPermissionsCountry.model_validate(
            await self._t.request("GET", path("v1", "DialingPermissions", "Countries", iso_code))
        )

    def high_risk_special_prefixes(
        self, iso_code: str
    ) -> _VoiceV1DialingPermissionsHrsPrefixesAsyncResource:
        return _VoiceV1DialingPermissionsHrsPrefixesAsyncResource(self._t, iso_code)


class VoiceV1DialingPermissionsBulkCountryUpdatesAsyncResource:
    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def create(self, *, update_request: str) -> VoiceV1DialingPermissionsCountryBulkUpdate:
        body = CreateVoiceV1DialingPermissionsBulkCountryUpdateRequest(
            update_request=update_request
        ).to_form()
        return VoiceV1DialingPermissionsCountryBulkUpdate.model_validate(
            await self._t.request(
                "POST",
                path("v1", "DialingPermissions", "BulkCountryUpdates"),
                data=body,
            )
        )


class VoiceV1DialingPermissionsAsyncResource:
    """Holder for async DialingPermissions resources."""

    def __init__(self, transport: AsyncTransport) -> None:
        self.bulk_country_updates = VoiceV1DialingPermissionsBulkCountryUpdatesAsyncResource(
            transport
        )
        self.countries = VoiceV1DialingPermissionsCountriesAsyncResource(transport)


class VoiceV1ExportDaysAsyncResource:
    """Calls Day export operations under ``/v1/Exports/Calls/Days`` (async)."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def list(self) -> VoiceV1ExportDayList:
        """List the account's exported Calls Day objects."""
        return VoiceV1ExportDayList.model_validate(
            await self._t.request("GET", path("v1", "Exports", "Calls", "Days"))
        )

    async def fetch(self, day: str) -> ExportArchive:
        """Download one Calls Day file, following its presigned redirect."""
        result = await self._t.fetch_bytes(path("v1", "Exports", "Calls", "Days", day))
        return ExportArchive(
            date=day,
            content=result.content,
            content_type=result.headers.get("content-type", "application/octet-stream"),
        )


class VoiceV1ArchivedCallAsyncResource:
    """Archived-call operations under ``/v1/Archives`` (async)."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._t = transport

    async def delete(self, date: str, sid: str) -> None:
        """Delete a call from Bulk Export without deleting the live Voice API call."""
        await self._t.request("DELETE", path("v1", "Archives", date, "Calls", sid))


class VoiceV1AsyncResource:
    """Holder for ``client.voice_v1.*`` sub-resources (async)."""

    def __init__(self, transport: AsyncTransport) -> None:
        self.byoc_trunks = VoiceV1ByocTrunksAsyncResource(transport)
        self.connection_policies = VoiceV1ConnectionPoliciesAsyncResource(transport)
        self.dialing_permissions = VoiceV1DialingPermissionsAsyncResource(transport)
        self.settings = VoiceV1SettingsAsyncResource(transport)
        self.source_ip_mappings = VoiceV1SourceIpMappingsAsyncResource(transport)
        self.ip_records = VoiceV1IpRecordsAsyncResource(transport)
        self.export_days = VoiceV1ExportDaysAsyncResource(transport)
        self.archived_calls = VoiceV1ArchivedCallAsyncResource(transport)
        self.archives = self.archived_calls
