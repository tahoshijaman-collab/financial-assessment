# AGENTS.md — Financial Assessment repository maintenance

## Scope and source authority

These repository-wide rules apply to AI agents and human maintainers. The user owns decisions about features, business rules, and deployment. Do not implement during an issue-collection or advice-only phase. Obtain clarification for unclear or conflicting requested behavior; keep unrelated features unchanged.

- The repository application entry point is `index.html`. It is intentionally a single-file HTML5 app, with desktop and mobile using the same model and form data.
- The current repository source and documentation are synchronized: `index.html`, SHA-256 `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6` (808,252 bytes). Before any subsequent patch, verify the checkout hash. Historical Graphite & Copper source: `5B9CA03051868A18927AF85FA1D294FC97F20260BE29798451C3E41D21673E26`. Do not rely on historical line numbers.
- At the start of each change, compute the actual source SHA-256, inspect Git status/version, check the README source fingerprint and match the requested issue against real DOM/function anchors. When the source differs, re-anchor and verify; do not trust historical line coordinates or silently replace the HTML. Ask for approval before reconciling distinct releases or altering financial assumptions.

## Required reading by task

Read [README.md](README.md), [AI Editing Protocol](docs/AI_Editing_Protocol.md), [Code Architecture Index](docs/StudyPermit_HTML5_Code_Architecture_Index.md), and [Change Impact Index](docs/StudyPermit_HTML5_Change_Impact_Index.md) before modifying code. Also read:

| Task | Required companion |
|---|---|
| Financial inputs, dates, sponsor/investor, calculations or report figures | [Business Rules](docs/Business_Rules.md) |
| Review of previous behavior / audit evidence | [Verification](docs/StudyPermit_HTML5_Verification.md) |
| Every code change, before and after | [Regression Test Cases](docs/Regression_Test_Cases.md) |
| Profiles, storage, JSON, CSV, PDF, permissions or GitHub synchronization | [Data Management and Security](docs/Data_Management_and_Security.md) |
| Any approved release | [Changelog and Version History](docs/Changelog_and_Version_History.md) |

## Change discipline

1. Identify the issue ID and owning code, reproduce with synthetic data, and establish current/expected behavior. Write down allowed edit scope and dependent areas to inspect.
2. Keep a reversible before-version. For I-53–I-60 use BR-02/04/05/06/07; own mandatory, upfront, academic and target gaps overlap and must not be added together. Change the smallest necessary code, preserve unrelated source, existing DOM IDs, listeners, data keys/schema and vendor block, and avoid broad reformatting. Do not rebuild the whole app for a local fix.
3. Use single financial calculation owners and raw values; do not introduce secondary arithmetic in presentation or exports. Preserve fee/term/availability distinctions, planned vs paid tuition deposit, mandatory sponsor-own funding of all tuition and bank upfront; other arrival costs reserve only after explicit opt-in, default unchecked, independent bank/optional paid reserves with no double counting, investor support for living only, separate Savings/FDR product inputs, no unconfirmed receipt assumption, and no investor repayment logic in this tool, unless the user expressly authorizes a new business rule.
4. Preserve shared desktop/mobile form state, supported themes, semantic status colors, keyboard accessibility and independent standard print/PDF rendering. For visual-only fixes, confirm raw calculations and serialized profile data do not change.
5. Inspect downstream impacts but edit dependencies only when strictly necessary. Preserve profile isolation, legacy import/migration and data integrity; never wipe browser storage or remote records as a test.

## Verification and release gates

- Compare source diff and prove protected areas are unchanged. Cross-check raw numbers against independent fixture calculations and existing cross-section totals.
- Run the executable [regression suite](tests/regression.py) with synthetic fixtures (see [test instructions](tests/README.md)) and relevant additional smoke tests: desktop/mobile, theme variants, keyboard calculator, profile add/duplicate/switch/reload, valid/invalid inputs and applicable exports. Use isolated test data and mocks.
- Test real download/file creation, opening/parse and content/visual integrity for PDF checklist/instructions/combined, CSV and JSON single/master; separate browser print. A download click, valid blob or a local state update alone is not evidence of successful OS save or remote sync.
- Record actual results, environment, exact source hash and evidence; distinguish PASS, FAIL and NOT RUN. Report blockers and limitations honestly. Historical tests are not new executions. Avoid regression claims without tests.
- Update the affected architecture and impact indexes, business rules (only when approved), regression spec, changelog and verification; refresh current fingerprints and line anchors for the corresponding version. Preserve prior release/audit history with its old hash.
- Review the final diff and deliver exact changed files, impact scope, validation outcomes and known limitations. Do not publish, deploy, or push an unrelated change without user authorization.

## Privacy and repository safety

This repository is public at the time of initial documentation import. Do not commit actual student/sponsor data, assessment exports, backups, credentials, personal screenshots, GitHub access tokens, or environment secrets to it. Use synthetic fixtures only. Never test live remote writes/deletes or authentication using real data/credentials; use mocked API or a private authorized test repository. Keep public repository identity defaults separate from active sync config; never embed tokens or enable implicit sync from a remembered token on page load. Do not rewrite history, delete files or change repo visibility/settings without explicit authorization. Be aware that auto-save, connection check, import and delete features can interact with GitHub; review the security documentation first.
