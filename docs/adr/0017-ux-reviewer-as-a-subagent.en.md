# ADR 0017: UX reviewer as a subagent instead of a sixth instance

**Status:** Accepted (2026-12-30)

## Context

The notes editor (see [ADR 0014](0014-own-markdown-editor.md)) is to become easier to use as a whole, for all players and on all common devices. What was missing for this was a separate view on usability and visual design.

## Decision

The reviewer is a subagent of the Frontend instance, `ux-reviewer`, because there it can read the code. It has read-only access and only gives recommendations. Frontend starts it only when a ticket or Thore Schuchardt explicitly asks for it. For the notes editor (ticket 121) the steps are:

1. **Testing** provides the screenshots and checks how the editor works.
2. **Frontend** starts the subagent, checks its recommendations, above all effort and risk, and marks where its own assessment differs.
3. **Thore Schuchardt** decides.
4. Only then are implementation tickets created. Ticket 121 itself changes no code.

The subagent has to label every finding as observed (on a screenshot), derived from the code, or assumed. This extends the rule from [ADR 0005](0005-observed-or-derived.md).

## Rejected alternatives

- **A sixth instance:** more coordination and one more window.
- **Frontend does the review itself:** it would be judging its own work.

## Consequences

- The subagent does not see the running app, only images and code. If a view, screen size or language is missing from the screenshots, it has to name the gap and can judge that part only from the code.
- The number of instances stays at five (see [The setup](../showcase/setup.md#ux-reviewer)).
- First experience: in ticket 121 it gave ten recommendations. Frontend deviated from or added to six of them, and nine are covered by follow-up tickets, fully or in part (status 2026-12-31). The result in the app is still open. See [Case study: UX reviewer](../showcase/ux-reviewer.md).

## Sources

Instruction from Thore Schuchardt on 2026-12-30 (context, alternatives and reasons); definition file of the subagent and frontend CLAUDE.md, section on the subagent (2026-12-30); ticket 121 and its review report; follow-up tickets 361–366.
