# AI Editing Protocol — controlled, minimal changes

Applies to `index.html`, baseline SHA-256 `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6`. Applies to AI and human maintainers. This is the recommended standing maintenance contract; it does not authorize future feature changes.

## 1. Before coding

- Establish the user's requested behavior, whether advice only or authorized execution, the exact current source and expected result. If the user is still collecting issues, record them and do not execute until approved.
- Compute the source fingerprint; compare with README and indexes. On mismatch, work from confirmed current source and re-anchor/re-index relevant ranges; do not use stale coordinates.
- Preserve an immutable input and work on a copy. Never edit a user's only backup, live branch or production student data as part of testing.
- Locate the I-xx route from [impact index](StudyPermit_HTML5_Change_Impact_Index.md) and exact owners from [architecture index](StudyPermit_HTML5_Code_Architecture_Index.md). Identify every producer/consumer including CSS, DOM IDs, event listeners, persisted fields, derived data, report/PDF/CSV and mobile.
- Propose an edit scope (which zones/IDs can change) and an inspection scope (what must be checked but normally unchanged). Resolve conflicts or ambiguous financial inputs with the user; do not invent values.

## 2. Scope guardrails

| Area | Standing rule |
|---|---|
| Calculations | `calculate()` is the main calculation owner; reuse raw `window.__calculation`, `window.__tuition` and formatted `window.__R` contracts. Do not duplicate arithmetic in reports/CSS or round intermediate values. |
| UI & state | Keep existing IDs, input semantics, label associations, selectors and listener order. Preserve unknown legacy fields until a deliberate migration is approved. |
| Themes | Use current theme token structure (THEME-01/02, CSS-20/21). Neutral highlights follow palette; preserve semantic good/warning/error distinctions and printed/report design. A visual-only change must not alter calculation or assessment data. |
| Mobile and desktop | The mobile accordion/dashboard and desktop sidebar operate on the same source form DOM. No duplicate financial inputs, duplicated IDs, second model, or separate divergent HTML. Preserve resize/hash navigation, keyboard access and print. |
| Storage | Keep format/version contracts, account IDs, profile boundaries and migration logic. Treat schema changes as cross-cutting work with compatibility tests; never erase local storage to make tests pass. |
| Export | Preserve target, dates, product split, warnings and document statuses in exports. Do not change generated PDF appearance for a screen theme edit. |
| Vendor | JS08 is embedded jsPDF vendor code. Do not reformat, modify or replace it during normal application patches. Preserve its license and boundaries. |
| Sources | Avoid mass formatting, line-ending normalization, broad search/replace, unsupported dependency additions, unrelated cleanup or unapproved “better” finance policies. |
| Sensitive data | No live student data, real access tokens, real remote writes, deletes or uploads in tests. No GitHub commit/deployment unless separately authorized for the concrete change. |

If an intended fix genuinely requires another owner, state the dependency and why it must change. Expand only the necessary scope. Never assume all impacted areas require edits.

## 3. Implementation and verification

1. Reproduce the problem using the baseline or a synthetic fixture. Record actual and expected observed behavior.
2. Make the smallest localized, readable change; favor preserving calculation/presentation/storage boundaries.
3. Compare a before/after source diff (prefer line-level plus targeted occurrence counts). Verify unrelated script blocks unchanged; for a CSS-only edit prove calculations and serialized assessment values invariant. Preserve HTML5 doctype, viewport, head style cascade and all script ordering.
4. Verify affected paths and related consumers using [Business Rules](Business_Rules.md) and [Regression Test Cases](Regression_Test_Cases.md). Test desktop and mobile, all affected themes, valid/missing/invalid data, persistence across reload, and relevant report outputs.
5. Export tests must separately record blob generation, real file download/write, successful open, correct content, layout, page numbers and no missing rows. A click/download event alone is not full success. Verify CSV raw values/escaping, JSON parsed round-trip, PDF all three modes; print flow is separate.
6. For GitHub, first simulate valid/failing API responses. Real connection/auto-save/import/delete testing only against an expressly permitted isolated test repository. Do not infer successful remote save from local data persistence.
7. Review browser console/errors and diff. If a test is blocked, mark NOT RUN with reason; no invented passes. Failed critical tests block release unless user knowingly accepts a documented exception.

## 4. Documentation and release

Update only docs affected by actual changes, but refresh release identifiers/fingerprints in all current source-dependent docs when source changes. Regenerate architecture line numbers/ID inventory for shifted code, update issue routes for new functionality, business rules for approved behavior changes, tests for new expected outcomes and verification for observed results. Historical proof must remain labeled with its original source hash, dates and limitations.
Record requested scope, observed diff, impacted-but-unchanged zones, test counts (counts are meaningful only for actual distinct executed cases), unresolved issues, release hash and prior hash in the changelog.

**Do not deliver “final” until the exact artifact is checked.** Deliver the new HTML and matching docs/version package; retain before file separately. If any artifact or export could not be verified, say so plainly.

## 5. Completion report template

```text
Requested issue / impact IDs:
Before behavior:
Changed anchors and file/range:
Unchanged protected areas:
Dependency checks:
Executed tests: PASS / FAIL / NOT RUN with evidence
Export status: generation / saved to disk / opens / content / layout
Data migrations or none:
Previous SHA-256:
New SHA-256:
Docs updated:
Remaining limitations / follow-up:
```

## 6. Current UX boundary and future features

Animation: the approved UX-01 implementation is screen-only CSS with 150–180 ms motion, reduced-motion and print guards. Do not animate raw financial numbers or replace shared inputs.
Popup notes: approved read-only field guidance uses a native accessible dialog, keyboard/touch focus return, explicit close and existing inline mandatory warnings. Do not move native labels into wrappers because amount-in-words depends on direct labels. Student-specific private notes require an approved data model, access/retention policy and explicit decision about JSON/GitHub/PDF sharing; private notes must not appear in student-facing PDFs by default.

Current operational UX: Save can retain a local profile when GitHub is not configured; UI must explicitly distinguish local/remote and partial remote master failure. JSON/CSV/PDF notifications report generation/download request, never assume user OS saved. Preserve unreadable storage before recovery.

Current r3 financial boundary: own funds must pay every tuition/deposit and mandatory bank upfront payment. Other arrival costs are reserved only when explicitly opted in (default unchecked); investor support may satisfy proof sizing and eligible living costs only. Use FN-OWN-01 + I-53–I-60 for edits. Treat manual historical reserve and separate tuition source as retired, but confirmed separate other-arrival funding is allowed; review old profile payment status and preserve archived data. No unapproved financial rate or repayment change.

Preserve r3 choice/reconciliation semantics. When changing the optional expense choice clear the prior confirmation; old r2 combined paid amounts cannot be silently classified as bank or optional paid. Reports distinguish all cost estimates from own listed reserve.

### r4 GitHub settings boundary (I-61)
Prefill only public metadata in JS03 CONFIG and form initialization. Active cfg remains disconnected until explicit Save settings, even when a local token was remembered. Do not embed tokens, store credentials in assessment data, or redirect existing tab settings. Test defaults, alternate destinations, mocked sync and raw model/export equality.
