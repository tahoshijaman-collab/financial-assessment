# Changelog and version history

Current application: `index.html`, prefilled GitHub connection identity, release 2027-01-02.r4. Current SHA-256: `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6`. Documentation package date: 2027-01-02. Source revision labels in this document are descriptive maintenance labels, not new application versions or Git commit hashes.

## Source lineage (verified fingerprints from audit)

| Revision | Source SHA-256 | Summary |
|---|---|---|
| Prior final (historical) | `2AE6B8317BB14334F9DE9E0C3E216572A52533828C0B9476E763F4C2DCC774A1` | Earlier final incorporating seven approved issues |
| HTML5 / Slate Blue & Coral (historical) | `61C12013065C66EF053BF3C5D787E3F06896E032492B45531DCB23C0C06C2A7C` | Existing standards-mode HTML5 retained; styles consolidated, third palette added |
| Neutral highlights (historical) | `6FB998B398D5C25AB13197051151BC0F385D358F0C472C2AE0DD257A9B6DDF45` | Screen-only theme-specific neutral highlights; preserve semantic statuses |
| Graphite & Copper (prior approved baseline) | `5B9CA03051868A18927AF85FA1D294FC97F20260BE29798451C3E41D21673E26` | Third palette replaced, graphite migration, retained functionality; 774,682 bytes / 2,731 physical lines |

### Seven earlier approved corrections (retained)

- #01/02 Investor Savings-only/FDR-only gating; separate Both amount, date, duration, receipt/access and maturity/charges.
- #03 Keyboard calculator, mouse and date functionality.
- #04 Investor access option explanations.
- #05 Pre-application planned own deposit and receipt not assumed; target deducts only paid deposit; repayment-specific logic removed, funding agreement remains.
- #06 Sage & Teal added to Classic Ivory; later third-theme changes documented below.
- #07 Responsive dashboard + shared-form accordion/nested 03A/B/C, desktop/print retained.

### HTML5 and theme history

HTML5 cleanup retained existing doctype and semantic form/dialog elements. Moved eight body style blocks to head with original 19-block order, added screen-only palette style, theme-color metadata and profile-independent selector. It was not a rewrite or full formal conformance certification. Slate Blue & Coral is historical, not a selectable current theme.

### 2027-01-01 — Neutral highlights

CSS-21/THEME-02 created theme-specific soft gold, sage green and third-palette highlight tokens. Semantic good/warn/error kept distinct; appearance scoped to screen. Prior audit recorded 77 theme checks and 79 targeted checks, PDF/CSV generated; OS saves canceled.

### 2027-01-01 — Graphite & Copper replacement

Four localized edit points: CSS-20 theme, CSS-21 neutral row, dropdown option and `setAppTheme`. Approved palette #303841, #52606D, #EBD9CE, #F8F5F2, #B77952. Legacy `glacier` preference maps to `graphite`. Source line count unchanged. Finance, profiles and PDF layout preserved. Exact hash reproduced. Source audit records 86 palette checks on exact revision and 79 functional checks immediately before final minor mobile icon/label refinement; a fresh Playwright run in new environment was not possible because Chromium was missing. Generated PDF/CSV evidence exists; actual OS saving not certified. Refer to verification for detail.

### 2027-01-01 — Documentation-only package

Added six documents: README, AI Editing Protocol, Business Rules, Regression Test Cases, Changelog, Data Management and Security. Preserved three existing current architecture/impact/verification Markdown documents byte-identically. No change to HTML or application repository; current SHA-256 unchanged. Existing audit retains historical title, and current revision appears in final entry. This release records static cross-check and file integrity; not a new app test execution.

### 2027-01-01.r1 — UX and reliability release

SHA-256 `3EAD152309645C3E9C8417267E3FA134F8A9360E09C53313C0934164BDAB3ED1` (792,357 bytes, 2,842 lines). Synchronized repository HTML from approved Graphite & Copper source, preserving business logic. Added CSS-22 / JS00 help and motion, save/export notifications, explicit local storage failure handling and partial GitHub save state; direct label/BDT word refresh protected. 158 automated assertions passed, zero failed with actual PDF/CSV/JSON files saved and parsed. Prior baseline PDF rendered pixels/text and CSV bytes equal. Remote student-data operations mocked, physical phones/Safari open. No student data uploaded. All current indexes regenerated; test runner/evidence included.

### 2027-01-01.r2 — Mandatory own-funded tuition and costs

SHA-256 `252C93C7997A4D62845512197F4C7D115F0AF3E2AA9E164757E43D5903D2D082` (801,651 bytes; 2,892 lines). User-approved own-only tuition/deposit/other-cost policy, auto cost reserve, paid timing, own extra-gap outputs, living-only eligible investor spending, bounded automatic proof sizing, legacy-review migration, synchronized report/CSV/PDF and indexes. Unrelated rates, repayment exclusion, themes, calculator and storage/export mechanisms maintained. 198 automated checks passed and zero failed. No real student data transmitted; remote operations mocked. Prior r1 commit retained in history.

### 2027-01-02.r3 — Other arrival costs opt-in

SHA-256 `FAC62C7E871123D8E6530B12AED1588FEC8894054C6D2B0D673B028E832C8BF4` (808,018 bytes; 2,916 lines). User clarified that tuition/deposit and mandatory bank upfront always use own listed funds, while other arrival expenses require a positive selection. Default unchecked; unconfirmed vs separately arranged distinguished, split reflected payments, preserve estimate totals, proof sizing, migrate r2 aggregate paid, update reports and indexes. 222 checks passed, zero failed. Previous r2 history preserved. Unrelated features unchanged; remote profile calls mocked.

## Maintenance version policy (recommended)

- Assign a unique release label (e.g. YYYY-MM-DD.rN) to each approved source revision; never reuse a label for differing bytes. Keep release label separate from Library version, Git commit, assessment schema version and master snapshot version.
- Keep immutable before/after HTML, corresponding docs, fingerprint, diff, test evidence and user-approved issue list. Prefer a small reviewed commit, still only with authorization.
- Every documentation fingerprint must match its intended source; when source changes, refresh affected anchors/IDs, impact routes, business rules and verification. Preserve historical verification as historical.
- If only documentation changes, state it clearly and retain source hash.
- Do not ship a silently changed tax/bank/immigration planning assumption, data schema or default.

## Rollback procedure

1. Identify affected release and correct prior verified hash. Back up current HTML and separately export protected student data; code rollback does not restore student data.
2. Restore the previous HTML and matching docs, not arbitrary prior snapshots. Verify hash and prior schema compatibility before opening with real data. Test in a fresh isolated browser profile.
3. If new release introduced persisted fields or migrations, assess backward compatibility first. Prefer a reviewed forward fix or explicit migration over blindly loading old code into updated data.
4. Repeat critical regressions and export checks. Deploy/commit only after user approval. Never erase browser storage or remote student history as a way to roll back code.
5. Record rollback reason, restored fingerprint, tests and any migration consequences.

## New release entry template

```text
Date / release label:
User-approved issue(s) + impact IDs:
Scope / changed anchors:
Behavior before → after:
Previous hash:
New hash:
Schema / compatibility impact:
Test results and environment:
Export generation / real saved file / open / visual check:
Docs regenerated:
Known limitations:
Rollback source:
```

### 2027-01-02.r4 — Prefill public GitHub connection identity

SHA-256 `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6` (808,252 bytes; 2,916 physical lines). JS03 prepopulates owner `tahoshijaman-collab`, repository `financial-assessment`, branch `main`. Save settings remains explicit; token is not embedded, persisted only via existing Remember mechanism, and other destinations are editable. No changes to financial model, layouts, schema or export code. Previous release [r3](https://github.com/tahoshijaman-collab/financial-assessment/commit/cf249ffd27036d670adda60c3f1a96b8cc127c14).

Verified 231 automated assertions passing, zero failures. [Current evidence](../tests/latest_results.json).
