# Case study: UX reviewer

On 2026-12-30 the `ux-reviewer` had its first assignment: the notes editor of the app. It is a subagent of the Frontend instance that only reads and recommends (see [The setup](setup.md#ux-reviewer) and [ADR 0017](../adr/0017-ux-reviewer-as-a-subagent.md)). This page shows how the review went, what the subagent contributed and where its limits were.

!!! note "Result still open"
    The improved editor is not live yet. The section [Result](#result) will be filled in when it is.

**Sources:** ticket 121 with its history, the test records and the review report on the ticket board, follow-up tickets 361–366, commit times. Status: 2026-12-31. Statements by Thore Schuchardt are marked as such.

## The editor before

The images show test data on the build server, version 2.6.1. The documents are in German.

[![Desktop: document list on the left, editor on the right, with a horizontal scroll bar at the bottom.](../assets/case-ux-reviewer/before-desktop-en.webp){ loading=lazy }](../assets/case-ux-reviewer/before-desktop-en.webp)

*Desktop: the list and the editor side by side. The scroll bar at the bottom is always there. "Ausrüstung" and "Ablauf" are lists, but their bullets and numbers are not shown.*

[![Tablet in portrait format: the text of the document is cut off on the right.](../assets/case-ux-reviewer/before-tablet-en.webp){ loading=lazy width=420 }](../assets/case-ux-reviewer/before-tablet-en.webp)

*Tablet, portrait: the text is cut off on the right.*

[![Phone: only the document list is visible, the selected document is violet.](../assets/case-ux-reviewer/before-phone-en.webp){ loading=lazy width=320 }](../assets/case-ux-reviewer/before-phone-en.webp)

*Phone, after tapping a document: only the colour of the line changes. The editor is outside the screen on the right.*

[![Editor with the cursor in an image: the Markdown code is shown instead of the image.](../assets/case-ux-reviewer/before-image-code.webp){ loading=lazy }](../assets/case-ux-reviewer/before-image-code.webp)

*Cursor in an image: the image disappears and its code is shown instead (German interface).*

## How it went

| Time | Who | Step |
|---|---|---|
| 2026-12-30, 18:18 to 18:48 | Testing | Takes screenshots in four screen sizes and checks the editor case by case |
| 19:03 to 19:11 | Frontend with `ux-reviewer` | The subagent assesses images and code. Frontend checks its recommendations against the code and writes the report |
| afterwards | Chat assistant | Summarises the report and builds a mockup (account by Thore Schuchardt, no commit) |
| by 2026-12-31, 10:47 | Thore Schuchardt | Approves the mockup and decides on the report |
| 2026-12-31, 10:44 to 10:47 | Board-Keeper | Creates the follow-up tickets 361–366 and archives ticket 121 |

The times are commit times, not pure working time.

## In numbers

| Figure | Value |
|---|---|
| Cases checked by Testing | 67: 28 as expected, 39 deviations, measured against common word processors |
| Text loss without a warning | 3 situations: reloading right after typing, switching documents without a connection, two devices with the same document |
| Recommendations | 10, the maximum the subagent is allowed to give |
| Recommendations where Frontend deviated or added something | 6 of 10 |
| Recommendations covered by a follow-up ticket, fully or in part | 9 of 10 |

## Recommendations and the cross-check

| No. | Recommendation | Where Frontend deviated, and why | Ticket |
|---:|---|---|---|
| 1 | Protect text from being lost | Risk: saving when the page closes is not enough, because browsers limit such requests to about 64 KB. The draft in the browser is the real protection, and storing it can fail too | 362 |
| 2 | Adapt the layout to the screen width | Effort: split into two steps. A separate page on phones is as much work again | 361 (step 1) |
| 3 | Show lists and continue them while typing | Risk: higher on Android, because of how its keyboards report text | 364, 366 |
| 4 | Switch bold, italic and headings on and off reliably | – | 366 |
| 5 | Get back to writing faster | – | 361 |
| 6 | Undo, keyboard shortcuts, a toolbar that shows the current format | Risk: the cause of the undo problem on Windows is not known, so it is clarified in a prototype first | 361, 365, 366 |
| 7 | Detect changes made on a second device | – | 363 |
| 8 | Treat images as a whole | Effort: medium to large instead of medium, because the image code stays in the text as invisible characters | 361, 366 |
| 9 | Paste from other word processors | Effort: large instead of medium once lists from Word are included | none so far |
| 10 | Align look and wording with the app | – | 361 |

## What the reviewer added

Testing had already found the main problems: lost text, invisible list markers, the cut-off editor on phone and tablet, and formatting that cannot be removed. The report credits the reviewer with these additional findings:

- **A bug in the code.** If the first line is empty and the cursor is at the very beginning, adding a heading or a list from the toolbar fails with an error. Frontend confirmed it by calling the functions directly. It has not been reproduced in the app yet.
- **Wrongly labelled images.** Two of Testing's screenshots do not show the state named in their label. Frontend checked this and agreed.
- **A gap in the evidence.** The save indicator is missing on the English screenshots that were meant to show it.

The report also names causes in the code that are not in Testing's records, for example that an error while leaving a document is swallowed. Frontend wrote the report, and the subagent's original answer is not on the board. For these points it is therefore not certain who found them.

## Limits

- The reviewer does not see the running app, only images and code.
- No real devices were used. Testing worked with Chromium only; Safari, Firefox, Edge and on-screen keyboards were not checked. The report contains a list of eight points for Thore Schuchardt to check on real devices.
- It was not a blind test. What bothered Thore Schuchardt was the split between list and editor, formatting, placing images and the look as a whole. These areas were named in the ticket as its focus. In Thore Schuchardt's assessment the report covers the first three, but the look only in details.

## What Thore Schuchardt decided

- Improve the existing editor instead of building a new one from blocks. The reviewer leaned the same way, and Frontend recommended it.
- Protection against text loss comes first.
- Everything looks like the rest of the app. The text itself also uses the app's font, and there is no font selection.
- The toolbar and the image buttons are changed together with the page layout.

## What did not go smoothly

The task was extended three times around the running test: once seconds before Testing started, and twice while it was working. The last change replaced the standard set three minutes earlier, from "mostly with a real keyboard, PC and iPad Pro first" to "all common devices are equal".

## Result

Open until the improved editor is live.
