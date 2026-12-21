"""Voice v1 resources — Twilio-compatible Voice v1 REST surface.

Sits outside the ``/2010-04-01/`` Twilio-API-classic namespace at ``/v1/`` paths.
The account is resolved from HTTP Basic auth — no ``AccountSid`` segment in
URLs. List responses carry the shared ``meta`` envelope (also reused by
Conversations v1), and dates are ISO-8601 ``date-time`` strings.

Eight resources live under ``client.voice_v1.*``:

- ``ByocTrunks`` (``BY``) — bring-your-own-carrier trunks.
- ``ConnectionPolicies`` (``NY``) with nested ``Targets`` (``NE``).
- ``Settings`` — DialingPermissions inheritance toggle (single per-account row).
- ``DialingPermissions`` — countries, high-risk prefixes and bulk updates.
- ``SourceIpMappings`` (``IB``) — bind an :class:`VoiceV1IpRecord` to a
  SipDomain so inbound calls from that IP route into the domain.
- ``IpRecords`` (``IL``) — standalone allowed source IPs.
- ``ArchivedCalls`` — deletion from Bulk Export; the 204 response has no model.
- ``ExportDays`` — list and fetch gzip JSON-lines Calls Day files.
"""

from __future__ import annotations

from typing import ClassVar, Literal

from pydantic import Field

from ._base import _Base, _Request
from .common import V1Page
from .common import VoiceV1Meta as VoiceV1Meta

# ---------------------------------------------------------------------------
# Response models
# ---------------------------------------------------------------------------


class VoiceV1IpRecord(_Base):
    """A standalone allowed source IPv4 (``IL…``).

    Attach to a SipDomain via :class:`VoiceV1SourceIpMapping` to make
    inbound calls from this CIDR route into the domain.
    """

    account_sid: str | None = None
    sid: str | None = None
    friendly_name: str | None = None
    ip_address: str | None = None
    cidr_prefix_length: int | None = None
    date_created: str | None = None
    date_updated: str | None = None
    url: str | None = None


class VoiceV1IpRecordList(V1Page[VoiceV1IpRecord]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    ip_records: list[VoiceV1IpRecord] = Field(default_factory=list)


class VoiceV1ExportDay(_Base):
    """One downloadable Calls Day object from Bulk Export."""

    day: str | None = None
    size: int | None = None
    create_date: str | None = None
    friendly_name: str | None = None
    resource_type: str | None = None
    redirect_to: str | None = None


class VoiceV1ExportDayList(V1Page[VoiceV1ExportDay]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    days: list[VoiceV1ExportDay]
    meta: VoiceV1Meta


class VoiceV1SourceIpMapping(_Base):
    """A binding of an :class:`VoiceV1IpRecord` to a SipDomain — ``IB…``.

    Inbound SIP traffic from the IpRecord's address is routed to the
    SipDomain referenced by ``sip_domain_sid``.
    """

    sid: str | None = None
    ip_record_sid: str | None = None
    sip_domain_sid: str | None = None
    date_created: str | None = None
    date_updated: str | None = None
    url: str | None = None


class VoiceV1SourceIpMappingList(V1Page[VoiceV1SourceIpMapping]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    source_ip_mappings: list[VoiceV1SourceIpMapping] = Field(default_factory=list)


class VoiceV1ByocTrunk(_Base):
    """A bring-your-own-carrier trunk (``BY…``)."""

    account_sid: str | None = None
    sid: str | None = None
    friendly_name: str | None = None
    voice_url: str | None = None
    voice_method: str | None = None
    voice_fallback_url: str | None = None
    voice_fallback_method: str | None = None
    status_callback_url: str | None = None
    status_callback_method: str | None = None
    cnam_lookup_enabled: bool | None = None
    connection_policy_sid: str | None = None
    from_domain_sid: str | None = None
    date_created: str | None = None
    date_updated: str | None = None
    url: str | None = None


class VoiceV1ByocTrunkList(V1Page[VoiceV1ByocTrunk]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    byoc_trunks: list[VoiceV1ByocTrunk] = Field(default_factory=list)


class VoiceV1ConnectionPolicy(_Base):
    """An origination ConnectionPolicy (``NY…``).

    Groups one or more :class:`VoiceV1ConnectionPolicyTarget` rows under a
    single named policy for outbound SIP egress routing.
    """

    account_sid: str | None = None
    sid: str | None = None
    friendly_name: str | None = None
    date_created: str | None = None
    date_updated: str | None = None
    url: str | None = None
    links: dict[str, str] | None = None


class VoiceV1ConnectionPolicyList(V1Page[VoiceV1ConnectionPolicy]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    connection_policies: list[VoiceV1ConnectionPolicy] = Field(default_factory=list)


class VoiceV1ConnectionPolicyTarget(_Base):
    """A single SIP-URI target inside a ConnectionPolicy — ``NE…``.

    Lower ``priority`` is preferred; ``weight`` load-balances among targets
    that share a priority.
    """

    account_sid: str | None = None
    connection_policy_sid: str | None = None
    sid: str | None = None
    friendly_name: str | None = None
    target: str | None = None
    priority: int | None = None
    weight: int | None = None
    enabled: bool | None = None
    date_created: str | None = None
    date_updated: str | None = None
    url: str | None = None


class VoiceV1ConnectionPolicyTargetList(V1Page[VoiceV1ConnectionPolicyTarget]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    targets: list[VoiceV1ConnectionPolicyTarget] = Field(default_factory=list)


class VoiceV1DialingPermissionsSettings(_Base):
    """The account-wide DialingPermissions inheritance toggle.

    Only ``dialing_permissions_inheritance`` is exposed here; defaults
    to ``False`` when never set.
    """

    dialing_permissions_inheritance: bool | None = None
    url: str | None = None


class VoiceV1DialingPermissionsCountry(_Base):
    """A country's dialing-permission flags; required fields are nullable."""

    continent: str | None
    country_codes: list[str] | None
    high_risk_special_numbers_enabled: bool | None
    high_risk_tollfraud_numbers_enabled: bool | None
    iso_code: str | None
    links: dict[str, str] | None
    low_risk_numbers_enabled: bool | None
    name: str | None
    url: str | None


class VoiceV1DialingPermissionsCountryList(V1Page[VoiceV1DialingPermissionsCountry]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    content: list[VoiceV1DialingPermissionsCountry]
    meta: VoiceV1Meta


class VoiceV1DialingPermissionsCountryBulkUpdate(_Base):
    """Result of a bulk country-permission update."""

    update_count: int
    update_request: str | None


class VoiceV1DialingPermissionsHrsPrefix(_Base):
    """One high-risk special prefix; the required prefix is nullable."""

    prefix: str | None


class VoiceV1DialingPermissionsHrsPrefixList(V1Page[VoiceV1DialingPermissionsHrsPrefix]):
    canonical_origin: ClassVar[str] = "https://voice.twilio.com"
    content: list[VoiceV1DialingPermissionsHrsPrefix]
    meta: VoiceV1Meta


# ---------------------------------------------------------------------------
# Request models (form-encoded bodies)
# ---------------------------------------------------------------------------


class CreateVoiceV1DialingPermissionsBulkCountryUpdateRequest(_Request):
    """Body for ``POST /v1/DialingPermissions/BulkCountryUpdates``.

    ``update_request`` is one JSON array string. Every array entry requires
    ``iso_code``, ``low_risk_numbers_enabled``,
    ``high_risk_special_numbers_enabled`` and
    ``high_risk_tollfraud_numbers_enabled``.
    """

    update_request: str = Field(alias="UpdateRequest")


class CreateVoiceV1IpRecordRequest(_Request):
    """Body for ``POST /v1/IpRecords``. ``IpAddress`` is required."""

    ip_address: str = Field(alias="IpAddress")
    friendly_name: str | None = Field(default=None, alias="FriendlyName")
    cidr_prefix_length: int | None = Field(default=None, alias="CidrPrefixLength")


class UpdateVoiceV1IpRecordRequest(_Request):
    """Body for ``POST /v1/IpRecords/{Sid}``. Only ``FriendlyName`` is mutable."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")


class CreateVoiceV1SourceIpMappingRequest(_Request):
    """Body for ``POST /v1/SourceIpMappings``. Both fields required."""

    ip_record_sid: str = Field(alias="IpRecordSid")
    sip_domain_sid: str = Field(alias="SipDomainSid")


class UpdateVoiceV1SourceIpMappingRequest(_Request):
    """Body for ``POST /v1/SourceIpMappings/{Sid}``. Only ``SipDomainSid`` is mutable."""

    sip_domain_sid: str = Field(alias="SipDomainSid")


class CreateVoiceV1ByocTrunkRequest(_Request):
    """Body for ``POST /v1/ByocTrunks``. All fields optional."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")
    voice_url: str | None = Field(default=None, alias="VoiceUrl")
    voice_method: Literal["GET", "POST"] | None = Field(default=None, alias="VoiceMethod")
    voice_fallback_url: str | None = Field(default=None, alias="VoiceFallbackUrl")
    voice_fallback_method: Literal["GET", "POST"] | None = Field(
        default=None, alias="VoiceFallbackMethod"
    )
    status_callback_url: str | None = Field(default=None, alias="StatusCallbackUrl")
    status_callback_method: Literal["GET", "POST"] | None = Field(
        default=None, alias="StatusCallbackMethod"
    )
    cnam_lookup_enabled: bool | None = Field(default=None, alias="CnamLookupEnabled")
    connection_policy_sid: str | None = Field(default=None, alias="ConnectionPolicySid")
    from_domain_sid: str | None = Field(default=None, alias="FromDomainSid")


class UpdateVoiceV1ByocTrunkRequest(_Request):
    """Body for ``POST /v1/ByocTrunks/{Sid}``. All fields optional."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")
    voice_url: str | None = Field(default=None, alias="VoiceUrl")
    voice_method: Literal["GET", "POST"] | None = Field(default=None, alias="VoiceMethod")
    voice_fallback_url: str | None = Field(default=None, alias="VoiceFallbackUrl")
    voice_fallback_method: Literal["GET", "POST"] | None = Field(
        default=None, alias="VoiceFallbackMethod"
    )
    status_callback_url: str | None = Field(default=None, alias="StatusCallbackUrl")
    status_callback_method: Literal["GET", "POST"] | None = Field(
        default=None, alias="StatusCallbackMethod"
    )
    cnam_lookup_enabled: bool | None = Field(default=None, alias="CnamLookupEnabled")
    connection_policy_sid: str | None = Field(default=None, alias="ConnectionPolicySid")
    from_domain_sid: str | None = Field(default=None, alias="FromDomainSid")


class CreateVoiceV1ConnectionPolicyRequest(_Request):
    """Body for ``POST /v1/ConnectionPolicies``. All fields optional."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")


class UpdateVoiceV1ConnectionPolicyRequest(_Request):
    """Body for ``POST /v1/ConnectionPolicies/{Sid}``."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")


class CreateVoiceV1ConnectionPolicyTargetRequest(_Request):
    """Body for ``POST /v1/ConnectionPolicies/{Sid}/Targets``. ``Target`` is required."""

    target: str = Field(alias="Target")
    friendly_name: str | None = Field(default=None, alias="FriendlyName")
    priority: int | None = Field(default=None, alias="Priority")
    weight: int | None = Field(default=None, alias="Weight")
    enabled: bool | None = Field(default=None, alias="Enabled")


class UpdateVoiceV1ConnectionPolicyTargetRequest(_Request):
    """Body for ``POST /v1/ConnectionPolicies/{Sid}/Targets/{Sid}``."""

    friendly_name: str | None = Field(default=None, alias="FriendlyName")
    target: str | None = Field(default=None, alias="Target")
    priority: int | None = Field(default=None, alias="Priority")
    weight: int | None = Field(default=None, alias="Weight")
    enabled: bool | None = Field(default=None, alias="Enabled")


class UpdateVoiceV1DialingPermissionsSettingsRequest(_Request):
    """Body for ``POST /v1/Settings``."""

    dialing_permissions_inheritance: bool | None = Field(
        default=None, alias="DialingPermissionsInheritance"
    )
