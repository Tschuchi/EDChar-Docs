# Case study: migrating the API to an OpenAPI spec

From the decision on 2026-12-02 to the GoLive of v2.5.0 on 2026-12-13, all API areas of EDChar were described in an OpenAPI spec, the app was switched to models generated from it, and the old field names were removed. This page shows how the instances worked through it: how the work was split, what Testing found, which rules were added along the way and what went wrong.

The technical decision and its alternatives are in [ADR 0016](../adr/0016-openapi-contract.md). This page is about the way of working.

**Sources:** ticket board and archive (tickets 256–339, rotated histories of tickets 27 and 76, `PROTOKOLL.md`), backend changelog and CI results recorded on the board. Counts are as of 2026-12-13 and labelled as on [Facts and figures](facts.md).

## Starting point

Field names that differed between frontend and backend had been a recurring source of bugs since the beginning (see [Incidents](incidents.md#field-name-mismatches-between-frontend-and-backend)). In two analyses, the backend instance (ticket 256) and the frontend instance (ticket 257) each examined their side, independently of each other. On 2026-12-02 Thore Schuchardt decided on an OpenAPI spec as the single source of truth, with a pilot area first (ADR 0016).

## In numbers

| Figure | Value | Source and method |
|---|---|---|
| Duration | 2026-12-02 to 2026-12-13 | First board entry of tickets 256 and 257, GoLive of v2.5.0 (counted) |
| Areas | 2 pilot areas, then 18 sections | `gm/sessions/` and `gm/characters/` (tickets 258–268), sections 1 to 11 with sub-sections 9a–9c and 10a–10f (tickets 270–305) (counted) |
| Analysis tickets | 2 | 256, 257 (counted) |
| Backend tickets "spec for …" | 20 | 258, 266 and the even numbers 270–304 (counted) |
| Frontend tickets "generated models for …" | 20 | 259, 267 and the odd numbers 271–305 (counted) |
| Tickets removing old names | 16 | 260, 268, 307, 321–324, 327, 329–335, 338 (counted). Sections without old names skipped this step |
| Side findings and follow-up tickets | 18, 3 of them still open | 261, 262, 263, 265, 269, 311, 313, 314, 315, 316, 317, 318, 325, 326, 328; open: 336, 337, 339. Each ticket names the ticket it came from (counted) |
| GoLives | 2 | v2.4.2 (2026-12-11/12, pilot areas) and v2.5.0 (2026-12-13, everything else) (counted) |
| Testing results with ❌ | 5 | Tickets 266, 287, 290, 294, 302 (counted from the field "Testing-Ergebnis") |
| API checks per CI run | 649 → 693 → 913 → 2,985 | 2026-11-07 before the migration, 2026-12-05 after the pilot spec (ticket 258), 2026-12-11 at v2.4.2 (ticket 268), 2026-12-13 at v2.5.0 (ticket 27). Each observed by the backend instance in CI |
| Endpoints in the spec | 197 of 197 | Operations in the spec of the live commit (counted) |

## How a section went through the board

Each section had one backend ticket and one frontend ticket. Game master and player side of the same topic shared one ticket. The order of the sections was proposed by the backend instance and approved by Thore Schuchardt on 2026-12-11; all tickets were created at once.

```mermaid
flowchart LR
    B[Backend<br/>spec, input validation,<br/>tests] --> T1[Testing]
    T1 --> F[Frontend<br/>models generated<br/>from the spec]
    F --> T2[Testing]
    T2 --> R[Release]
    R --> A[Backend<br/>removes old names]
    A --> T3[Testing] --> R2[Release in a<br/>later GoLive]
```

1. **Backend:** describes the section in the spec, adds the input validation the spec requires, and extends the API test suite. Responses contain the new camelCase names and, for the time being, the old names as well. The ticket records whether old names exist ("Altnamen: ja/nein").
2. **Testing:** checks every response of the section against the spec, sends requests that violate the spec (they must be rejected with 400 and change nothing), and records what the app sends while clicking through it on the build server. The result ends with a line saying whether the ticket may be released without Thore Schuchardt.
3. **Frontend:** takes over the checked state of the spec, generates the models and replaces untyped maps and fallback chains in the section.
4. **Testing:** checks the app on the build server against the spec.
5. **Removal:** once the frontend ticket is released, the Board-Keeper creates the ticket that removes the old names.

## Rules added along the way

The ticket board's protocol grew during the migration. The rules are summarised here, not quoted.

- **Release without Thore Schuchardt, only for this migration (from 2026-12-11):** "Release" is normally set only by Thore Schuchardt. For tickets of the spec migration, a Testing result with "release without Thore: yes" is enough; the Board-Keeper then sets "Release" itself. A ❌, an open question or a blocker still goes to Thore Schuchardt. The GoLive itself stays his decision. 35 tickets carry that line in a Testing result (counted).
- **Removal only in a later GoLive (from 2026-12-12):** a ticket that removes old names never goes live in the same GoLive as its frontend ticket. Reason: see v2.4.2 below.
- **Removal blocked until the frontend is live (from 2026-12-13):** new removal tickets are blocked until the GoLive of their frontend ticket, not just until its release. Reason: see v2.5.0 below.
- **Testing first for side findings:** tickets created from a side finding start with Testing reproducing it on the build server. Only a confirmed finding goes to the backend; otherwise the ticket goes to Thore Schuchardt with the result (for example tickets 311 and 316).

## What Testing found

Five Testing results ended with ❌ (all observed on the build server):

| Ticket | Finding | Reaction |
|---|---|---|
| 266 | Setting a participant's status to the value it already had returned 404. The endpoint treated "no row changed" as "not found". | Fixed by the backend in the same ticket, then passed on retest. |
| 287 | Regression: the app no longer sent the circle of the first discipline when starting a second discipline. The frontend had taken over a state of the spec from before the fix in ticket 316. | Frontend took over the newer spec and sent the field again. |
| 290 | Importing the app's own export failed when the character had no second discipline (`null` was rejected). This existed only on the development branch, never live. | Backend accepted the value again. |
| 294 | Three unused endpoints that were to be removed were still there. | Removed in the same section. |
| 302 | A legend entry created by the app could no longer be edited: its ID had 36 characters, the spec allowed 30. | Spec and validation corrected to 36 characters. |

Side findings became tickets of their own. Examples: session attendees from other campaigns (262), a legend reason longer than the column it was copied into (311), the field for the second discipline that the server ignored (316), HTML-escaped text in JSON (314), the number of players lost when editing a campaign (325). Ticket 311 also revealed that the schemas of the build and live databases differed (313); the build database was aligned with live (326). How these errors came to light is described in [ADR 0016](../adr/0016-openapi-contract.md#what-the-spec-uncovered).

## What went wrong

**v2.4.2: live backend and live app did not match.** The pilot went live with v2.4.2, including the removal of the old names in both pilot areas. The backend goes live first in every GoLive. Afterwards, the frontend GoLive stopped: the upload to the build server failed with a connection timeout (recorded by the frontend instance on 2026-12-11). Until the app followed, the live backend delivered only the new names in `gm/sessions/` and `gm/characters/` while the live app still read the old ones. The merge commits of backend and frontend are 28 minutes apart (2026-12-11 23:35 and 2026-12-12 00:03, commit times); when the frontend deploy finished is not recorded. Consequences: a retry for uploads and SSH steps in both pipelines (ticket 310) and the rule "removal only in a later GoLive".

**v2.5.0: the removal was already on the development branch.** The rule from v2.4.2 decided when a removal goes live, but not when it is built. The removal tickets for the sections were released one after another and were already on the development branch when v2.5.0 was prepared, together with their frontend tickets. According to the protocol, this forced an exception for v2.5.0, recorded on the board on 2026-12-13: the frontend GoLive starts immediately after the backend GoLive. Before the GoLive, Testing ran all app checks of the migrated sections against the build server with the removal included (observed: 198 of 198, plus the separate checks for 293 and 303). Consequence: the rule that new removal tickets stay blocked until their frontend ticket is live.

**A regression between two tickets (287/316).** Ticket 316 fixed a field that the server ignored. Ticket 287 had generated its models from an older state of the spec, so the app stopped sending that field (see above). Testing found it in the acceptance test of 287, because the same check belonged to the acceptance of 316 on the same day.

## Result

- Since v2.5.0, every endpoint is in the spec and checked in CI; the app reads all areas through generated models (observed on live, 2026-12-13).
- The old field names are removed. Two were still left after v2.5.0: `passion_id` in the passion details was replaced by `passionID` with v2.5.1 on 2026-12-16 (339), and `talent_id` in the talent details was removed with v2.5.2 on 2026-12-18 (337).
- Requests with the old spellings of the character key are rejected (307).
- The API test suite grew from 649 to 2,985 checks per run.
