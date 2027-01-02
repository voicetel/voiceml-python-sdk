# Changelog

All notable changes to the VoiceML Python SDK are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed

- Run lint, packaging, and tests on Python 3.14 while retaining the Python 3.10
  floor and the existing 3.10–3.13 test matrix.
- Updated the package and module version metadata to 0.9.25.
- Synchronized the vendored public OpenAPI fixture with canonical 0.9.25
  (canonical snapshot SHA-256 `39ff1d105e50da0d04ead719b9fb1c06e90fe6fb63c8c2287df3b3fff280881e`;
  vendored fixture SHA-256 `8bbf111270a6b96bef207a575af55cb628ae8202ba4e83ef6baa8f373e0970fc`),
  covering 207 paths and 366 operations. The Conversations service webhook
  configuration `method` field is now nullable, with type `["string", "null"]`
  and enum `["GET", "POST", null]`.
- The canonical snapshot also contains the previously unexposed
  `meetingProvider.fetch` and `rtcTurnProvider.fetch` diagnostic reads and the
  SIP domain update `DomainName` field. They remain unexposed by this source-only
  fan-out; no runtime operation or request/response model was changed.
- Updated the package and module version metadata to 0.9.24.
- Synchronized the vendored public OpenAPI fixture with canonical 0.9.24
  (canonical snapshot SHA-256 `1b13ef740d5339fbc88f347c3b9e45e3645651fa9f03b093f019736fdc95472d`;
  vendored fixture SHA-256 `631a020674312d4bbea913a4deee2c268c16b4596fa13691756e5877dc30e2ec`),
  covering 207 paths and 366 operations. The Balance operation and field
  descriptions now reflect carrier-billing live values and the 0.00/USD fallback
  stubs.
- The canonical snapshot also contains the previously unexposed
  `meetingProvider.fetch` and `rtcTurnProvider.fetch` diagnostic reads and the
  SIP domain update `DomainName` field. They remain unexposed by this source-only
  fan-out; no runtime operation or request/response model was changed.

## [0.9.22] - 2026-12-26

This release includes the canonical 0.9.22 API changes.

### Added

- `SipMessageWaiting` and `UpdateSipMessageWaitingRequest`, with
  `client.sip.domains.message_waiting(domain_sid, username)`
  (`_SipDomainMessageWaitingResource` / async) exposing `fetch`, `update`
  (`NewMessages`/`OldMessages` form fields, whole numbers 0-99999, at least
  one) and `delete` for
  `/2010-04-01/Accounts/{AccountSid}/SIP/Domains/{DomainSid}/MessageWaiting/{Username}.json`
  (`sip_message_waiting.fetch`, `sip_message_waiting.update`,
  `sip_message_waiting.delete`).

### Changed

- Synchronized the vendored public OpenAPI fixture with canonical 0.9.22
  (canonical snapshot SHA-256 `3c3a1f2c93ff9c1ac8c3fd2fec95cdf1da0bf1ed0627dbb9bba347ac02886266`;
  vendored fixture SHA-256 `2475aaa684b36d134e0a7fec817b881ef3a1d55ff48561fa0ebdf1d6db12624b`),
  covering 205 paths and 364 operations.

## [0.9.21] - 2026-12-25

This release includes the canonical 0.9.21 API changes.

### Added

- `client.voice_v2_recording_configurations` (`VoiceV2RecordingConfigurationsResource`)
  and its async counterpart with `create`, `fetch` (by id or `unique_name`), `list`
  (`page_size`/`page_token` -> `pageSize`/`pageToken`, `{content, meta}` response),
  `update` (PUT full replace) and `delete` for `/v2/Configurations/Recording` and
  `/v2/Configurations/Recording/{IdOrUniqueName}` (`voice.v2.recordingConfigurations.*`)
  on the default host with JSON bodies.

### Changed

- Synchronized the vendored public OpenAPI fixture with canonical 0.9.21
  (canonical snapshot SHA-256 `08a01232fad6d3ee6d64f2e942b57b9b8e1de25ea8f6cac6e9dbee6640c07018`;
  vendored fixture SHA-256 `dc90b51a09f7e524ef03901327b356a29221bc6bad7427c14e0e2e88228a5c69`),
  covering 204 paths and 361 operations.

## [0.9.20] - 2026-12-24

This release includes the canonical 0.9.20 API changes.

### Added

- `client.sip.credential_lists.credentials(list_sid).delete_provision_code(credential_sid, provision_code_sid)`
  and its async counterpart revoke a device provisioning activation code with
  `DELETE /2010-04-01/Accounts/{AccountSid}/SIP/CredentialLists/{CredentialListSid}/Credentials/{Sid}/ProvisionCodes/{ProvisionCodeSid}.json`.
  The operation sends no request body and returns no content on 204. Revocation
  does not rotate the SIP password or disconnect a phone that already redeemed
  the code; unknown, foreign, mismatched and already-revoked grants raise the
  canonical `NotFoundError`.

### Changed

- Synchronized the vendored public OpenAPI fixture with canonical 0.9.20
  (canonical snapshot SHA-256 `7f67ea08224056f2c0c42935ed27a88c308690185a56cbe253c75d6408599dda`;
  vendored fixture SHA-256 `d1db8af1c775f0d4820dc42275024baf17533f60e616cb04aa92a5752fbf0260`),
  covering 202 paths and 356 operations.

## [0.9.19] - 2026-12-23

This release includes the canonical 0.9.19 API changes.

### Changed

- Service-scoped Bindings list now accepts repeatable `BindingType` and `Identity`
  query parameters, encoded as repeated form fields.
- Conversations error and 202 responses are documented more precisely.
- Synchronized the vendored public OpenAPI fixture with canonical 0.9.19
  (canonical snapshot SHA-256 `a6522c9861e87cfa445d066b4669bf15bcba15aa58a0580cdf0ec21740771406`;
  vendored fixture SHA-256 `c205ab88f6a5c0c87e91be1a92cfa1873145963c22f244277c674f076030ea00`),
  covering 201 paths and 355 operations.

## [0.9.18] - 2026-12-23

This release includes the canonical 0.9.18 API changes.

### Changed

- Messaging Service `inbound_request_url`, `fallback_url`, and `status_callback`
  are nullable until a request names them.
- Messaging Service responses now include `links` and
  `us_app_to_person_registered`.
- Synchronized the vendored public OpenAPI fixture with canonical 0.9.18
  (canonical snapshot SHA-256 `fc6d20a8236c8d7811d8d9248cab55c6265654582e135c7bdc02adbe6cd5a47c`;
  vendored fixture SHA-256 `ef341c7028efe37568ae24e171aec9a6c1df06e9ef29768dad10357c26084eb1`),
  covering 201 paths and 355 operations.

## [0.9.17] - 2026-12-22

This release includes the canonical 0.9.17 API changes.

### Changed

- Archive deletion (`DELETE /v1/Archives/{Date}/Calls/{Sid}`) is documented as
  asynchronous: a 204 acknowledges the deletion and the archive files are
  rewritten asynchronously.
- `DELETE /v1/Archives/{Date}/Calls/{Sid}` now documents a 503 response when
  archive deletion is not configured on the deployment.
- `GET /v1/Exports/Calls/Days` now documents a 404 response when the deployment
  has no exported-day store.

## [0.9.16] - 2026-12-22

This release includes the canonical 0.9.14, 0.9.15 and 0.9.16 API changes.

### Added

- Account- and service-scoped Conversation Message Channel Metadata fetches, sync and
  async: `conversations(conversation_sid).messages.channel_metadata(message_sid).fetch()`
  and the equivalent under `services(chat_service_sid).conversations(conversation_sid)`.
  Both return the new `ConversationsV1ConversationMessageChannelMetadata` model.
- Service-scoped User Conversation `fetch`, `update` and `delete`, sync and async, under
  `services(chat_service_sid).users(user_sid).conversations`. Updates accept
  `last_read_message_index`, `last_read_timestamp` and `notification_level`; added the
  `UpdateConversationsV1ServiceUserConversationRequest` model.
- `configuration_filters`, `configuration_triggers` and `configuration_replay_after`
  on account- and service-scoped Conversation Webhook create and update. Filters and
  triggers are encoded as repeated dotted form fields.

### Changed

- Account- and service-scoped Conversation Message Receipt `status` is nullable. The
  documented values remain open to future server values, and unknown fields remain
  preserved on response models.
- `ConversationsV1ConfigAddressList.addresses` is renamed to
  `address_configurations`, matching the required response array in the spec.
- The VoiceML provisioning-code extension now documents the valid `AB23-CDEF` example,
  its four-character groups pattern, and an exact code length of nine.
- Synchronized the vendored public OpenAPI fixture with canonical 0.9.16
  (canonical snapshot SHA-256 `7c12f4e936b6905174dfcddd998a8d61d9882e025eb0220715269d88f8e8eff1`;
  vendored fixture SHA-256 `83f186d65a77fd566070c725fceb89ac23855bd47ebb48d4918a760928cefd2e`
  after the established public base-URL substitution), covering 201 paths and
  355 operations. The idempotency-enabled operation count remains 55.

## [0.9.13] - 2026-12-22

### Added

- `client.sip.credential_lists.credentials(list_sid).provision_code(credential_sid, domain=...)`
  and its async counterpart: the VoiceML extension
  `POST /SIP/CredentialLists/{CredentialListSid}/Credentials/{Sid}/ProvisionCodes.json`
  mints a single-use, 30-day device provisioning activation code for one SIP
  credential. `Domain` accepts a bare provisioning label or a full
  `<label>.vml.voice.tel` name, and the operation supports `idempotency_key=`.
  Added the `SipProvisionCode` and `CreateSipProvisionCodeRequest` models.
- Synchronized the vendored public OpenAPI fixture with canonical 0.9.13
  (canonical snapshot SHA-256 `ea1344b9994190cd4c3047341c7a217283b16978b6412d8f56030abd24395612`;
  vendored fixture SHA-256 `79b6c6271105f9f098c0a331694043863eadebcf0de548618be04c15b71aba82`
  after the established public base-URL substitution), covering 198 paths and
  350 operations.

## [0.9.12] - 2026-12-21

### Added

- Synchronized the vendored public OpenAPI fixture with canonical 0.9.12
  (canonical snapshot SHA-256 `3cb336e0cd924800f115af7d96371df3162a150b580ff4475e35befb3206d139`;
  vendored fixture SHA-256 `d299809f96895bc2a831743a2c59c25be10fb8401fc56da37ed0ef303f539117`),
  covering 197 paths and 349 operations.
- `client.voice_v1.archived_calls.delete(date, sid)` and its `archives` alias,
  sync and async: `DELETE /v1/Archives/{Date}/Calls/{Sid}` removes an archived
  call from Bulk Export without deleting the live Voice API call. The 204
  response is idempotent and has no response model.
- Added `client.voice_v1.export_days.list()` and `.fetch(day)`, sync and async,
  for `GET /v1/Exports/Calls/Days` and `GET /v1/Exports/Calls/Days/{Day}`.
  Added the `VoiceV1ExportDay` and `VoiceV1ExportDayList` response models;
  fetching follows the presigned redirect without forwarding credentials to a
  different host.
- Restored the `VoiceV1ArchivedCall` tag and the `Voice v1 — Archived Calls`
  tag group in the pinned fixture while preserving its public base-URL
  substitution, and added the `VoiceV1ExportDay` tag to that group.

## [0.9.11] - 2026-12-21

### Added

- Synchronized the vendored public OpenAPI fixture with canonical 0.9.11
  (`0798892b7ac90024f68c43adc7adc6c8dd978e2b44e5ef2cd51d76491e1dc3c0`,
  346 operations, including the 0.9.10 Message Feedback contract update).
- `UpdateCallRequest.time_limit` (`TimeLimit`) for `calls.update`.
- `CreateParticipantRequest.byoc` (`Byoc`) for conference participant create.

### Changed

- `CreateMessageFeedbackRequest.outcome` (`Outcome`) is now required and
  accepts only `confirmed` or `unconfirmed`; `messages.create_feedback` now
  requires the `outcome` keyword argument. Message Feedback create answers 200;
  missing/invalid outcomes are 400/70002 or 400/20001, and an unknown message is
  400/code 0.

## [0.9.9] - 2026-12-20

### Added

- Synchronized the vendored public OpenAPI fixture with canonical 0.9.9
  (`436308bed369364bf8deba787242193a29ca9fb3d9ad7893f2cc342f031d0194`,
  346 operations).
- `calls.start_recording` (`POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Recordings.json`)
  now accepts `trim` (`Trim`), matching the canonical recording-create schema:
  `trim-silence` trims leading and trailing silence from the finished recording,
  while the REST default is `do-not-trim` (unlike the `<Record>` verb). The field
  is an open string — any other value trims nothing, exactly as live Twilio
  accepts every spelling.

## [0.9.8] - 2026-12-20

### Added

- Synchronized the vendored public OpenAPI fixture with canonical 0.9.8
  (`fb28d1cd363954d85cfb46583a750806ecd475acfcad58f484e4f41aba2e9e1f`,
  346 operations).
- Added the complete conference participant create/update fields, conference
  announcements, full typed Incoming Phone Number routing forms, caller-ID lookup,
  retention backups, recording channel selection, Messaging Service advanced opt-out,
  and `Page` / `PageToken` throughout the v1 and v2 list surfaces.
- Exposed typed response fields for application Connect, fetch-only notification
  details, and all-null Pricing Phone Number Country payloads.

### Changed

- Queue `MaxSize` now follows the canonical 1–5000 request range; omitting it retains
  the server default. Conference completion is optional when the update only supplies
  announcement fields.
- Raised the minimum `httpx` version to 0.28.1 and the development test floor to
  `pytest` 9.0.3, `pytest-asyncio` 1.x, and `pytest-httpx` 0.36.2 so the minimum-
  dependency CI lane stays compatible and free of the known pytest advisory.
- Corrected the README contract count to 346 of 346 operations.

## [0.9.5] - 2026-10-21

### Added

- `calls.create` (`POST /2010-04-01/Accounts/{AccountSid}/Calls.json`), sync and async,
  accepts `time_limit` (`TimeLimit`) — max call duration in seconds. There is no
  client-side validation: the server rejects an explicit `0` or a value above `14400`
  with error 13216, a negative value disables the limit, and omitting it keeps the
  4-hour default cap.
- `conferences.create_participant`
  (`POST /2010-04-01/Accounts/{AccountSid}/Conferences/{ConferenceSid}/Participants.json`),
  sync and async, accepts three new optional parameters:
  - `conference_status_callback` (`ConferenceStatusCallback`) — the participant's
    conference lifecycle webhook URL.
  - `conference_status_callback_method` (`ConferenceStatusCallbackMethod`) — `GET` or
    `POST` (server default `POST`).
  - `conference_status_callback_event` (`ConferenceStatusCallbackEvent`) — space- or
    comma-separated conference event filter (server default `"start end"`).
- `conferences.update_recording`
  (`POST /2010-04-01/Accounts/{AccountSid}/Conferences/{ConferenceSid}/Recordings/{Sid}.json`),
  sync and async, now forwards `pause_behavior` (`PauseBehavior`) — with
  `status="paused"`, `"skip"` drops the paused span from the recording while
  `"silence"` (the server default) keeps it. Mirrors the call-recording update.
- `applications.create` / `.update`
  (`POST /2010-04-01/Accounts/{AccountSid}/Applications.json`,
  `POST /2010-04-01/Accounts/{AccountSid}/Applications/{Sid}.json`), sync and async,
  accept five new optional parameters:
  - `sms_url` (`SmsUrl`) — inbound-SMS webhook URL for the application.
  - `sms_method` (`SmsMethod`) — `GET` or `POST`.
  - `sms_fallback_url` (`SmsFallbackUrl`) — called when the `SmsUrl` TwiML fails.
  - `sms_fallback_method` (`SmsFallbackMethod`) — `GET` or `POST`.
  - `public_application_connect_enabled` (`PublicApplicationConnectEnabled`).
- `messages.create` (`POST /2010-04-01/Accounts/{AccountSid}/Messages.json`), sync and
  async, accepts scheduled-send parameters:
  - `send_at` (`SendAt`) — schedule the message for a future UTC time (`datetime`,
    rendered ISO-8601); the server requires `schedule_type` and
    `messaging_service_sid` alongside it.
  - `schedule_type` (`ScheduleType`) — `"fixed"` is the only accepted value.
- `calls.start_transcription`
  (`POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Transcriptions.json`), sync
  and async, accepts three new optional parameters:
  - `speech_model` (`SpeechModel`) — engine-specific model hint (e.g. Deepgram's
    `nova-3`).
  - `enable_automatic_punctuation` (`EnableAutomaticPunctuation`).
  - `intelligence_service` (`IntelligenceService`).
- The vendored OpenAPI fixture (`tests/fixtures/voiceml-openapi.json`) is refreshed to
  spec 0.9.4.

### Removed

- `StartTranscriptionRequest.status_callback` (`StatusCallback`) is renamed to
  `status_callback_url` (`StatusCallbackUrl`) on `calls.start_transcription`: the old
  name was never applied server-side. `status_callback_method` /
  `status_callback_events` are unchanged.

## [0.9.4] - 2026-10-21

### Added

- `incoming_phone_numbers.create` / `.update`
  (`POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers.json`,
  `POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{Sid}.json`), sync and
  async, accept three new optional request parameters:
  - `voice_application_sid` (`VoiceApplicationSid`) — bind the number to a voice
    application.
  - `status_callback` (`StatusCallback`) — webhook URL for inbound-call status events.
  - `status_callback_method` (`StatusCallbackMethod`) — HTTP method for that webhook.
- `outgoing_caller_ids.create`
  (`POST /2010-04-01/Accounts/{AccountSid}/OutgoingCallerIds.json`), sync and async,
  accepts four new optional verification parameters:
  - `call_delay` (`CallDelay`) — seconds to wait before placing the verification call.
  - `extension` (`Extension`) — extension to dial after the call connects.
  - `status_callback` (`StatusCallback`) — webhook URL for verification status events.
  - `status_callback_method` (`StatusCallbackMethod`) — HTTP method for that webhook.
- The vendored OpenAPI fixture (`tests/fixtures/voiceml-openapi.json`) is refreshed to
  spec 0.9.3, and the contract harness carries `VALUE_OVERRIDES` for the new fields.

## [0.9.3] - 2026-10-18

### Breaking changes

- **Removed the six methods for endpoints the API no longer serves** (the server answers
  `405` / code `20004`), sync and async:
  - `calls.list_streams` — `GET /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Streams.json`
  - `calls.get_stream` — `GET /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Streams/{Sid}.json`
  - `calls.list_siprec` — `GET /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Siprec.json`
  - `calls.get_siprec` — `GET /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Siprec/{Sid}.json`
  - `calls.list_transcriptions` — `GET /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Transcriptions.json`
  - `calls.get_transcription` — `GET /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Transcriptions/{Sid}.json`

  The list models `StreamList`, `SiprecList` and `TranscriptionList` are removed. Starting
  and stopping streams, SIPREC sessions and transcriptions (`start_*` / `stop_*`, the
  `POST` operations) is unchanged.
- **`iter()` returns a lazy iterator instead of a list** and follows the server's
  `next_page_uri` (with its `PageToken`) instead of incrementing `Page`. Wrap it in
  `list(...)` if you need a list. Affects `calls`, `conferences`, `messages`, `queues`,
  `recordings` and `sip.domains`.
- **List envelopes no longer have `total` or `num_pages`** (the server stopped sending
  them); `page` / `page_size` are now optional and `start`, `end`, `first_page_uri`,
  `previous_page_uri` and `next_page_uri` are typed on every `/2010-04-01` list.
- `calls.list` / `calls.iter` (`GET /2010-04-01/Accounts/{AccountSid}/Calls.json`): removed
  the non-spec `start_time_gte` / `start_time_lte` filters (`StartTime>=` / `StartTime<=`).
  Use `start_time_gt` / `start_time_lt` / `start_time`.
- `incoming_phone_numbers.create` / `.update`
  (`POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers.json`,
  `POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{Sid}.json`): removed
  `friendly_name`, which the API does not let you set.
- `incoming_phone_numbers.create_local` / `create_mobile` / `create_toll_free`
  (`POST /2010-04-01/Accounts/{AccountSid}/IncomingPhoneNumbers/{Local,Mobile,TollFree}.json`):
  these accept only `phone_number`, `voice_url` and `voice_method`; `voice_fallback_url`,
  `voice_fallback_method` and `friendly_name` are removed (they now use the new
  `CreateTypedIncomingPhoneNumberRequest`).
- `calls.send_user_defined_message(call_sid)`
  (`POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/UserDefinedMessages.json`): the
  `payload` argument is removed; the operation declares no body parameters (and the
  server answers `501`).
- `conferences.update_recording`
  (`POST /2010-04-01/Accounts/{AccountSid}/Conferences/{ConferenceSid}/Recordings/{Sid}.json`)
  sends only `Status`; it now takes `UpdateConferenceRecordingRequest` (an
  `UpdateRecordingRequest` is still accepted, but its `pause_behavior` is not sent).
- `PaymentCapture` (`calls.update_payment`,
  `POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/Payments/{Sid}.json`) accepts
  only the six values the spec defines; the `*-matcher` values are removed.
- The spec now types the list-valued form parameters as arrays, and the request models
  follow it — the field is a list and each value is sent as a repeated key (a single
  space- or comma-separated string is no longer the SDK's spelling):
  - `CreateCallRequest.recording_status_callback_event` /
    `StartRecordingRequest.recording_status_callback_event` /
    `StartConferenceRecordingRequest.recording_status_callback_event`:
    `str` → `list[RecordingStatusCallbackEvent]` (`in-progress`, `completed`, `absent`)
  - `CreateParticipantRequest.status_callback_event`,
    `CreateApplicationRequest.status_callback_event` /
    `UpdateApplicationRequest.status_callback_event`:
    `str` → `list[CallStatusCallbackEvent]` (`initiated`, `ringing`, `answered`,
    `completed`)
- **Request models reject unknown fields** (`extra="forbid"`): a misspelled argument
  raises `pydantic.ValidationError` instead of being sent as a wire parameter.
- **Enum-typed request fields are constrained to the spec values** (`Literal`), e.g.
  `voice_method="get"` now raises. This restores the `Literal["GET", "POST"]` typing on
  the IncomingPhoneNumbers request models and resource arguments and extends it to every
  enum in the spec.
- **Response models are tolerant readers**: every field the spec marks nullable is now
  `X | None` (for example `Call.sid`, `Call.account_sid`, `Call.direction`,
  `Call.date_created`, `Participant.muted`), and enum-typed response fields accept unknown
  values as plain strings. Type checkers will ask you to handle `None`.
- `calls.get_notification` and `notifications.get` return a typed `Notification` instead
  of a `dict`; `NotificationsList.notifications` and `EventsList.events` are typed
  (`Notification`, `CallEvent`).
- `ApiError.code` is an `int` (numeric strings are converted); network failures raise
  `APIConnectionError` / `APITimeoutError` (subclasses of `ApiError`, `status_code == 0`)
  instead of a bare `ApiError`; a 2xx response that is not JSON raises an `ApiError`
  whose message says "could not decode".
- `POST` / `PATCH` requests are no longer retried on 5xx responses or read timeouts — see
  *Fixed*.
- Requests always go to the configured `base_url` (or product host); the `base_url` of an
  injected `http_client` is no longer used.
- Minimum `pydantic` raised from 2.6 to **2.8**: pydantic 2.6 and 2.7 cannot be installed
  on Python 3.13 (no `pydantic-core` wheels), so they could not be tested. 2.8.0 and
  `httpx` 0.27.0 (the unchanged `httpx` floor) are now tested in CI on Python 3.10.

### Fixed

- **Duplicate calls / messages**: `POST` and `PATCH` are retried only on `429` and on
  connection-establishment failures (DNS, connection refused, connect timeout, TLS
  handshake, pool timeout). `GET` / `HEAD` / `DELETE` / `PUT` are retried on
  429/500/502/503/504 and on connect / read failures.
- **Pagination never terminated or failed on page 2**: iterators and the new helpers
  follow `next_page_uri` verbatim and stop when it is null, empty or absent.
- `Retry-After` is parsed as delta-seconds **or** an HTTP-date; values above 60 seconds
  raise immediately (no hour-long sleep) with `error.retry_after` set; backoff uses full
  jitter (0.5 s base, 8 s cap). Discarded responses are closed before retrying.
- `calls.update_recording(call_sid, "Twilio.CURRENT", …)` now sends
  `…/Recordings/Twilio.CURRENT.json`; the `.json` suffix comes from the route instead of
  "does the last segment contain a dot".
- Every caller-supplied path segment is percent-encoded (RFC 3986 unreserved set kept):
  `../` can no longer traverse, `?` / `#` can no longer inject a query or truncate the
  path, and E.164 numbers (`+` → `%2B`) are encoded exactly once.
- `http_client=` no longer splits traffic across hosts or ignores `base_url`.
- `client.diagnostics` goes through the normal transport (injected client, timeout,
  proxy, User-Agent), sends no `Authorization` header, and maps a `503` from `/health` to
  `ServerError` instead of leaking `httpx.HTTPStatusError`.
- `RecordingAudio.via_redirect` reports whether the server redirected to archived audio.
- `HealthStatus.warnings` / `failures` are optional and default to empty lists.
- `ApiError.message` exists (the README promised it).
- SIP domain, credential-list, IP-ACL and IP-address lists accept the spec's
  `FriendlyName` filter; `conferences.list_recordings` accepts the `DateCreated` filters;
  `assistants_v1.assistants.list` accepts `page` / `page_token`.
- Pricing `countries.fetch` encodes the country code and is typed with the product's
  model instead of `object`.
- JSON request bodies are serialised compactly and identically regardless of the `httpx`
  version.
- The 22 lint errors and import-order issues introduced by the September type-safety
  sweep are fixed; the sweep's removal of every `# type: ignore` is kept, and `ruff`,
  `ruff format` and `mypy --strict` are clean.

### Added

- The 4 operations documented by the final spec revision (sync and async):
  - `client.monitor_v1.alerts.list / iter / fetch` — `GET /v1/Alerts`,
    `GET /v1/Alerts/{Sid}` (failure events: call-scoped errors and messaging
    delivery failures; `LogLevel` / `StartDate` / `EndDate` / `PageSize` filters,
    `meta` envelope, single page today)
  - `client.messages.create_feedback(message_sid, outcome=…)` —
    `POST /2010-04-01/Accounts/{AccountSid}/Messages/{Sid}/Feedback.json`
    (`Outcome`: `confirmed` / `unconfirmed`)
  - `client.accounts.rotate_key()` —
    `POST /2010-04-01/Accounts/{AccountSid}/RotateKey.json`; returns
    `AccountWithKey` with the freshly generated `api_key` (excluded from `repr()`;
    the previous key stops working immediately)
- The 36 operations that had no SDK method (sync and async):
  - `client.accounts.fetch()` / `.update(...)` — `GET` / `POST /2010-04-01/Accounts/{Sid}.json`
    (a concurrent modification raises `ConflictError`, code 20409)
  - `client.balance.fetch()` — `GET …/Balance.json`
  - `client.outgoing_caller_ids.list / iter / create / get / update / delete` —
    `…/OutgoingCallerIds.json`, `…/OutgoingCallerIds/{Sid}.json`
  - `client.messages.list_media / get_media / delete_media` —
    `…/Messages/{MessageSid}/Media.json`, `…/Media/{Sid}.json`
  - `client.exports.list()` / `.download(date)` — `…/Exports.json`, `…/Exports/{Date}`
  - `client.transcriptions.list / iter / get / delete` — `…/Transcriptions.json`,
    `…/Transcriptions/{Sid}.json`
  - `client.recordings.list_transcriptions / get_transcription / delete_transcription` —
    `…/Recordings/{RecordingSid}/Transcriptions.json`, `…/Transcriptions/{Sid}.json`
  - `client.conferences.start_recording` — `POST …/Conferences/{ConferenceSid}/Recordings.json`
  - `client.diagnostics.openapi_yaml()` / `.openapi_yml()` — `GET /openapi.yaml`, `/openapi.yml`
  - `client.usage_records.list / iter / list_all_time / list_daily / list_last_month /
    list_monthly / list_this_month / list_today / list_yearly / list_yesterday` —
    `…/Usage/Records.json` and `…/Usage/Records/{AllTime,Daily,LastMonth,Monthly,ThisMonth,Today,Yearly,Yesterday}.json`
  - `client.sip.registrations.list / iter` — `GET …/SIP/Registrations.json`
  - `client.messaging_v1.services.phone_numbers(service_sid).list / create / fetch / delete` —
    `/v1/Services/{ChatServiceSid}/PhoneNumbers[/{Sid}]` on the messaging host
- `messages.create`: `media_url` (MMS, repeated `MediaUrl` keys), `validity_period` and
  `status_callback_method`; `body` is optional, with a client-side check that `body` or
  `media_url` is present.
- IncomingPhoneNumbers create/update: `sms_url`, `sms_method`, `sms_fallback_url`,
  `sms_fallback_method` and `sms_application_sid` (`AP…`); list filters `friendly_name`,
  `beta`, `origin` on all four list operations.
- Applications: `message_status_callback`, `sms_status_callback`. Call recordings:
  `recording_track` on start, `pause_behavior` on update.
- Response fields: IncomingPhoneNumber `subresource_uris`; Application `sms_*`,
  `message_status_callback`, `sms_status_callback`; Recording `track`; MessagingService
  `advanced_opt_out`; typed `Notification` and `CallEvent` models.
- Webhook signature validation: `voiceml.validate_request`, `voiceml.RequestValidator`
  and `voiceml.webhooks.compute_signature`.
- Pagination helpers: `client.next_page(page)`, `client.paginate(page)` (lazy, every list
  type), `Resource.next_page(page)`, and async `iter()` / `paginate()` on `AsyncClient`.
  `/v1` `meta.next_page_url` is followed only on the configured product host
  (`PaginationError` otherwise).
- Diagnostics-only client: `Client()` / `AsyncClient()` without credentials.
- `APIConnectionError`, `APITimeoutError`, `MethodNotAllowedError` (405),
  `PaginationError`; `ApiError.retry_after`.
- `datetime` / `date` values for date filters are serialised as ISO-8601 UTC /
  `YYYY-MM-DD`; dict values for JSON-typed form fields as compact JSON.
- A spec-driven contract test (`tests/contract`) that calls every public method and
  checks it against the vendored OpenAPI document, including 333/333 operation coverage,
  and a tolerant-decoding test over synthesized null / minimal / unknown-enum /
  extra-field payloads. The vendored fixture is the final spec (333 operations;
  `SmsApplicationSid` restored, list-valued form parameters typed as arrays,
  OpenAPI 3.1 null typing).

### Security

- `POST` requests that may already have been processed are never replayed (no duplicate
  calls or SMS from SDK retries).
- Binary downloads (recording audio, exports) follow redirects manually: `Authorization`
  is dropped when the scheme or host changes and https→http downgrades are refused.
- Path segments are percent-encoded, so untrusted identifiers cannot retarget
  authenticated requests.
- Pagination never sends credentials to a host other than the configured product host.
- Secret fields of `UpdateAccountRequest` (`aws_secret_access_key`, `stt_http_token`,
  `tts_http_token`) are excluded from `repr()`; the freshly rotated key on
  `AccountWithKey.api_key` is excluded the same way; the client, transports, resources
  and errors never include the API key in their string output.
- The test suite blocks all network access.

### Docs

- README rewritten: correct operation count (333 of 333), working examples (executed by
  the test suite), the retry / `Retry-After` policy, pagination without `total`,
  webhook validation, diagnostics without credentials, and accurate authentication
  wording — VoiceML uses your AccountSid and a VoiceML API key in the HTTP Basic
  positions Twilio SDKs use; Twilio-issued credentials do not work.
- SECURITY.md: supported versions are `0.9.x`; documents the retry and redirect policy.
- Package metadata: the licence is declared as `LicenseRef-MIT-Commons-Clause` with the
  `LICENSE` file (PEP 639) instead of plain MIT / an OSI classifier; the homepage points
  at the documentation.
- Example phone numbers use the fictional `+1 415 555 01xx` range.

### Packaging and CI

- CI runs `ruff check`, `ruff format --check` and `mypy --strict`, the test suite on
  Python 3.10–3.13, the test suite against the minimum `httpx` / `pydantic`, and builds
  the distributions with `twine check --strict`, a check that test fixtures are not
  shipped, and a clean-environment import smoke test.
- Publishing runs the full CI workflow first and refuses to publish unless the tag
  matches the package version.
