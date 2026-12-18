# ADR 0016: An OpenAPI spec as the single source of truth for the API

**Status:** Accepted (2026-12-02). Migration completed with v2.5.0 (2026-12-13), the last old field names were removed with v2.5.1 and v2.5.2 (tickets 339, 337)

## Context

Mismatched field names between frontend and backend were a recurring bug pattern from the start (see [ADR 0011](0011-charkey-at-the-interface.md)). ADR 0011 made `charKey` the standard name and let the API accept all older spellings. That stopped requests from failing, but it did not remove the pattern. Two analyses from 2026-12-02 (backend ticket 256, frontend ticket 257) found, derived from the code:

- **Responses** named fields after the database column they were read from. The character key appeared as `character_key`, `charKey`, `toCharKey` or `fromKey`/`toKey`, depending on the endpoint. 29 endpoints returned whole rows (`SELECT *`), so a new column changed the response without anyone noticing.
- **Requests** from the app used `charKey` 79 times, `character_key` 35 times and `characterKey` 5 times. This only worked because the backend accepted all three.
- **The app** read most responses as untyped maps. It contained more than 50 fallback chains such as `c['character_key'] ?? c['charID'] ?? c['id']`, mostly in the game master views.
- **The API contract**, a hand-written Markdown file, had drifted: one endpoint was missing, one response format was out of date, and the endpoint counts were wrong.

The general conditions: the API runs on shared hosting with one PHP process per request. One person develops the app, at about 10 hours a week. A migration can only happen step by step, without a big bang.

## Decision

The decision was made by Thore on 2026-12-02, based on both analyses:

1. **One machine-readable contract:** An OpenAPI spec in the backend repository describes every endpoint, with request and response. It replaces the hand-written API contract area by area.
2. **No URL change:** The existing endpoints (one PHP file per action) stay as they are. OpenAPI can also describe RPC-style endpoints such as `POST /gm/sessions/create_session.php`.
3. **camelCase in responses**, in line with the `charKey` decision from ADR 0011.
4. **The spec is binding:** If the spec and the server disagree, the server changes (decision of 2026-12-07). Each area therefore also gets input validation as the spec describes it.
5. **The migration is completed:** At the end, all endpoints are in the spec.

## Rejected alternatives

From the backend analysis (ticket 256). The effort figures are the analysis's estimates, not measurements.

- **Status quo** (hand-written contract): no effort, but nothing prevents the frontend from naming a field differently from the response. Such a mismatch only shows up at runtime.
- **Resource-oriented REST with a router** (URLs like `/characters/{key}/armor`): an estimated 60–100 additional hours. Every frontend call and every URL in the API test suite would have to change. It does not help against mismatched field names.
- **GraphQL:** an estimated 120–200 hours until the old API could be retired. The risks named: permissions would have to be checked on every type instead of once per endpoint, and a gap there leaks data. N+1 queries. File uploads and downloads would remain REST anyway, so two API styles would run side by side. The main benefit against the field name problem, a typed schema with code generation, comes from OpenAPI at a fraction of the effort.
- **gRPC:** ruled out in advance. It needs a permanently running process or a C extension and HTTP/2 on the server, and Flutter Web would need gRPC-Web with a proxy. Neither is available on shared hosting.

**Choice of the pilot area:** The backend analysis recommended `macros/` as the pilot, because it is small and low-risk. The frontend analysis (ticket 257) suggested `gm/sessions/`. Since all areas would be migrated anyway, Thore had no preference between the two. The choice fell on `gm/sessions/` because that is where most of the frontend's fallback chains were. The pilot was meant to show whether the approach solves the actual problem, mismatched field names, and not only whether the technology works (decision of 2026-12-02).

## How the migration works

**Pilot first (tickets 258–265):** `gm/sessions/` (five endpoints) was the first area. It fixed the conventions that all later areas follow: structure of the spec, schema check in the tests, configuration of the model generator.

**Then area by area:** The remaining endpoints are grouped into 11 areas. Larger areas are split further, which gives 18 sections, each with one backend ticket and one frontend ticket (tickets 270–305). Game master and player side of the same topic go into one ticket. The order was proposed by the backend instance (ticket 266) and approved by Thore on 2026-12-11.

**Old field names are phased out in three steps per area:**

1. **Backend:** The spec describes the area. Responses deliver the new camelCase names and, for a while, the old names as well. The spec marks the old names as `deprecated`.
2. **Frontend:** The app generates its models for the area from the spec. The generator leaves out deprecated fields, so the new models only know the new names.
3. **Backend:** Once the frontend is accepted, a separate ticket removes the old names from responses and spec.

Build and live must never reach a state in which the app reads a field the server no longer sends. An area without old names skips step 3 (decision of 2026-12-11).

## Technical safeguards

**Backend, in the CI of every push:**

- **Responses:** The API test suite checks every response of an endpoint in the spec against its schema. The status code must be described, and response objects are strict (`additionalProperties: false`). A renamed field, a wrong type, an extra field or an undescribed status code turns the run red.
- **Requests:** The suite also checks its own requests against the spec. If a request violates the spec and the server still answers with 2xx, the check fails. This catches gaps between spec and input validation. It cannot catch the reverse: a request that matches the spec can still be rejected for business reasons, which explicit tests cover.
- **The spec itself:** A lint step checks that the spec is valid OpenAPI and that the bundled single file is up to date. A self-test proves that the checks detect deliberately wrong cases.

Proven in the pilot (ticket 258, observed in CI): a deliberately added required field in the spec turned the run red with `Schema-Abweichung bei data: 'campID' is a required property`. Reverting the change turned it green again.

**Frontend:**

- The app keeps a copy of the spec at a fixed backend commit. The commit is recorded in the generator configuration and in the header of every generated file.
- A small generator written in Dart, with no additional packages, produces typed models per area. The request helpers stay; there is no generated API client. The generator also turns length limits (`maxLength`) from the spec into constants, which the app uses, for example, to limit the session title field (ticket 265).
- A CI step regenerates the models and turns red if they no longer match the copy of the spec.

The spec is not uploaded to the server, and no new software runs there. In production, two things change per area: the response fields, and the input validation, which now rejects requests the server used to accept (see Consequences).

## What the spec uncovered

Writing the spec meant describing every field and status code exactly. That brought up errors that had existed before:

- **Session attendees from other campaigns (ticket 262):** While testing the pilot, the testing instance observed that a game master could add a character from outside the campaign as a session attendee. The session list then showed that character's name. With a known character key, a game master could read the names of other players' characters. Attendees are now checked against the campaign's members.
- **The spec was stricter than the server (ticket 263):** The spec limited the session title to 100 characters and required a date. The server silently cut a 101-character title and accepted `"kein-datum"` as a date (observed). After the decision "the spec is binding", the server answers both with 400. The app limits the title field to 100 characters (ticket 265).
- **A wrong 404 (ticket 266):** Setting a character's campaign status to the value it already had returned 404 "Character not found in campaign". The cause, derived from the code: the endpoint read "no row changed" as "not in the campaign", but the database reports no changed rows when the value stays the same. The new spec described the case correctly, and the test against it showed the difference.
- **Fallback chains (tickets 259 and 267):** The game master views read the character list with chains such as `c['character_key'] ?? c['charID'] ?? c['id']`. With generated models, these chains are gone in the migrated areas.
- **Unused endpoints (ticket 258):** Comparing the spec work with the app's calls showed that 5 of 192 endpoint files are not called by the app (derived from the code). They were documented, not deleted at first. While the areas went into the spec, five endpoints the app did not call were removed (tickets 272, 294 and 302).
- **A text that did not fit (ticket 311):** When a player claims legend points, the game master's reason becomes the name of a legend entry. The spec allowed 200 characters for the reason, the legend entry stored only 50 (derived from the code). The legend entry now stores 200 characters as well.
- **A field the server ignored (ticket 316):** When a second discipline is started, the app sends the circle of the first discipline, which the legend point costs of the second discipline depend on. The server did not store it (derived from the code). On live, one character was affected; Thore corrected it by hand.
- **Escaped text in JSON (ticket 314):** The invitation preview returned the campaign name HTML-escaped, so `A & B` appeared as `A &amp; B` in the app. JSON responses now return text as stored; escaping is up to the display.

## Status

Live since v2.5.0 (GoLive of 2026-12-13; version 2.5.0, backend commit `b1e7029` and app commit `c41058f` observed on live):

- **Spec complete:** every endpoint is described in the spec and checked in CI (tickets 270–304): 197 operations on 187 paths (counted in the spec of the live commit).
- **App:** the app reads all areas through generated models (tickets 271–305).
- **Old field names removed:** responses and requests use only the camelCase names (tickets 321–335 and 338; areas without old names skipped this step). Requests with the older spellings `character_key` or `characterKey` are rejected with 400 (ticket 307).
- **Two exceptions at that time:** `passion_id` in the passion details and `talent_id` in the talent details. Both are gone since, see below.

Changed with v2.5.1 (GoLive of 2026-12-16; version 2.5.1, backend commit `25db400` and app commit `94e5292` observed on live; the details are derived from the code of these commits):

- **Passion details:** they send the name as `passionID` instead of `passion_id` (ticket 339).
- **Talent details:** the app reads only `talentID` and no longer needs `talent_id` (ticket 336). This cleared the way for ticket 337.

Changed with v2.5.2 (GoLive of 2026-12-18; version 2.5.2, backend commit `0b40076` and app commit `0002de4` observed on live):

- **Talent details:** they send the name only as `talentID`; `talent_id` is gone (ticket 337; observed on build by the Testing instance for all 314 talents). The spec no longer contains a field marked as `deprecated` (counted).

## Consequences

- A field name exists in one place. A deviation on either side turns a CI run red before a test on the build server sees it.
- Every area costs one backend and one frontend ticket, plus one ticket for removing old names where there are any. The backend analysis estimated 50–70 hours of backend work for the complete spec.
- Input validation becomes part of every area, so the migration changes behaviour: requests the server used to accept quietly are now rejected with 400. Before tightening a check, the backend instance looks at what the app actually sends; differences go to Thore as a question.
- During the migration there were two references: the spec for migrated areas and the hand-written API contract for the rest. Since all areas are in the spec, the spec is the reference.

## Sources

Tickets 256 and 257 (analyses, decision of 2026-12-02), 258–260 (pilot), 262, 263 (decision of 2026-12-07), 265, 266, 267, 268 (order and shortened procedure, decisions of 2026-12-11), 270–305 (remaining areas), 307 (old key names in requests), 311, 314, 316 (findings), 321–335 and 338 (removal of old field names), 336, 337 and 339 (last exceptions).
