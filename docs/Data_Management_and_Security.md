# Data Management and Security — storage, recovery and safe testing

Source: `index.html` · SHA-256 `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6`.

This is a description of implemented storage behavior plus recommended safeguards. It is not a security certification, legal compliance audit or evidence of encrypted storage. Student and sponsor financial information is sensitive. Treat JSON, CSV, PDF and screenshots as confidential.

## 1. Data locations and contracts

| Location / identifier | Purpose / actual behavior |
|---|---|
| `study_permit_students_trial_v1` (localStorage) | Profile object `{profiles,current}`; each profile has name, data, savedData, dirty. Draft key `new-student-draft`. Persisted on this browser origin, not universal cloud synchronization. |
| `study_permit_display_theme_v1` (localStorage) | Device/origin display preference, plain theme string (ivory, sage, graphite). Former glacier maps to graphite. Not a student field. |
| `study_permit_trial_token` (localStorage) | GitHub token stored only when Remember token is checked and settings saved; JSON-encoded string, not encrypted. Uncheck and save settings to remove it from local storage; in-memory token remains usable in the tab. |
| `tausif_canadian_study_permit_assessment_v2` | Legacy constant in JS01; current active profile persistence is JS03. Do not assume legacy key is active or delete it without compatibility review. |
| GitHub settings | Owner/repository/branch/token held in JS03 cfg memory; Settings form defaults owner `tahoshijaman-collab`, repo `financial-assessment`, branch `main`. Active owner/repo stay empty until explicit Save settings. Settings remain editable and tab-scoped except the optional remembered token. |
| Single assessment | `format: "TausifStudyPermitAssessment", version: 1, savedAt, fields, sponsorData, incomeSources, incomeItems, docStatus` |
| Single profile wrapper | `{id,name,data}` |
| Master | `{format:"StudyPermitMaster",version:1,savedAt,students:[{id,name,data},...]}`; master exports real profiles, not the draft. |

`collectAssessment()` serializes id-bearing fields, checkbox booleans, sponsor accounts (stable IDs and dates), income items and checklist statuses. `applyAssessment()` restores forms and recalculates derived values. Legacy fields may be migrated (FDR/Savings split and access/receipt, older income/defaults); retired repayment checklist keys removed. Disabled inactive product inputs may still be serialized, but must not count while inactive. Do not treat derived editable/read-only display fields as financial proof.

## 2. Local profile behavior

- JS03 `capture()` runs roughly every 500 ms and on beforeunload; reads current form, marks substantial changes dirty, stores current profile, preserves selection. On switch, captures previous and applies new profile. A dirty bullet indicates unsaved remote state, not proof of local backup or GitHub save.
- Add names normalized to unique IDs; copy current is explicit and clears document status. Reset is confirmed and local first. Profile switching must never modify another student's content.
- Browser localStorage is origin-specific (scheme/host/port), browser-profile-specific, and may be unavailable in private browsing, limited by quotas, or wiped by site-data clearing. Opening the same HTML at a different URL/device may not show earlier profiles. File URL storage behavior varies by browser. Current JS03 read/write helpers surface persistent local-storage errors. If a stored collection cannot be read or parsed, further profile storage writes are blocked for that session to preserve original bytes. If quota/write fails, data remains in memory; export JSON and retry after fixing storage. Local retention is not guaranteed merely because an edit appeared on screen.
- Export a protected backup **before** browser cleanup, changing device, migrating source, importing, or forced reload. A draft must be converted to a named real profile to be included in master export. Do not clear localStorage for troubleshooting on a live user profile.

## 3. GitHub behavior (current JS03 implementation)

- The r4 public identity defaults do not trigger startup remote reads/writes or activate a remembered token. Save settings explicitly connects the selected destination for the tab. Check connection remains a separate explicit action. With a valid configured repository and token, manual Save opens a student picker, snapshots selected `data`, and creates a timestamped file at `students/<id>/<id>_YYYY-MM-DD_HH-MM-SS[-NN].json`. A master snapshot is separately created at `master/master_YYYY-MM-DD_HH-MM-SS[-NN].json`. Each creates a new file; collisions get a suffix. Local and remote steps are not atomic; a student save can succeed while master fails. The current notification explicitly reports partial master failure; if GitHub is unconfigured the Save control can persist the named profile locally and explicitly says GitHub is not connected.
- Trusted form edits schedule remote auto-save after about 30 seconds idle when configuration is ready (interval checks every 1 second). Auto-save saves pending dirty student snapshots, without a master snapshot on each auto-save. This means configuration can cause remote writes without pressing the floating Save button. Do not use real settings in tests.
- `loadNewest()` reads the `students` tree, selects newest date-stamped per-student JSON, supports older flat files, and has legacy `master.json` fallback if no student tree. Normal load skips dirty local profiles; explicit Load from GitHub confirms a forced replacement and may discard their unsaved local edits. Do not expect all edits across devices to merge automatically. Same-second suffix ordering and concurrent devices must be tested before promising conflict-free sync.
- Check connection checks repository/branch and POSTs a tiny unused Git blob to test write access. It does not commit a file but is not strictly read-only.
- Delete profiles selects explicit records and deletes corresponding remote student files (including legacy flat path) then writes a master snapshot; it requires GitHub token. A partial failure can leave prior remote operations completed. Historical snapshots/commits and backups may retain data; deletion is not guaranteed irreversible erasure.
- GitHub API requests use Bearer token in browser fetch. No claim of secure production authentication, multi-user permission isolation or encrypted profile storage. The current executable tests exercise mocked GitHub save/load/partial failure and auto-save. Actual remote student-profile operations remain unverified. Use mock API and a private disposable test repository with explicit permission before testing remote save/load/delete.

## 4. Import/export contracts

| Operation | Current behavior / safe handling |
|---|---|
| Single JSON export | Exports chosen named real profile wrapper; timestamped name. Not encrypted. |
| Master JSON export | Exports current local data for all real profiles; unsaved changes can be included; draft excluded. |
| Import JSON | Choose existing/new named profile, confirm replace. Accepts wrapper or assessment; underlying apply checks assessment format. Local import dirty until save/auto-sync. Creating a new target before choosing file can create an empty profile. |
| Import master | Checks master header/list, confirms update/add matching IDs; profiles absent from file remain unchanged. May immediately write imported snapshots and master if configured, otherwise local. No atomic transaction or complete malicious-file/schema validation is guaranteed. |
| CSV | Contains financial input fields, summaries, accounts, product timing, allocation, income/checklist rows. Treat as confidential; quotes are escaped but spreadsheet formula-injection protections should be independently assessed before opening untrusted data. |
| PDF and print | Student-facing outputs contain profile-specific financial/checklist information; check recipient and active profile before sharing. Screen theme independent of standard PDF design. |

Import only trusted backups after verifying format/version and file contents. Back up first, test in a clean isolated profile, and compare counts, amounts/statuses, dates and checklist keys. Avoid importing untrusted JSON because validation is partial and dynamic rendering merits a security review. Never send a master file when only one student's report is required.

## 5. Recommended security and operational safeguards (not implemented claims)

- Keep application code separate from confidential student backups; use private appropriately access-controlled storage for records, even when hosting HTML publicly. Do not put records in a public GitHub repo, published site, shared screen or public issue.
- Prefer a fine-grained, least-privilege repository-scoped token, no broader permissions; limit access and expiry, rotate/revoke after suspicious exposure. Avoid Remember on shared devices. Do not paste tokens into AI conversations, source, docs, screenshots, Git history or exports. Client-side localStorage is accessible to scripts running in that origin; hiding input text is not encryption. The token remains in memory unless the Remember option is explicitly enabled; the storage value is not encrypted.
- Restrict individual device/browser access, use protected/encrypted backup location, control sharing and retention. No real student content in developer fixtures, documentation or automation. Separate authorized counselor notes if implemented, explicit export/share policy, no automatic student-facing inclusion.
- Regular verified backups: export master and required individual files; check schema, number of named profiles, sample totals/statuses, open an isolated restore. Keep dated copies and integrity hashes in authorized protected storage. Retain only according to appropriate organizational policy. Secure deletion outside app requires separately designed process; history may persist.
- Never perform real remote operations solely to verify behavior without explicit test authorization. Use a mock API / dedicated sandbox. Connection check can write a blob; master import and auto-save can write files; deletion is remote/destructive.
- Future production hardening to consider separately: server-managed authentication and authorization, encrypted storage/backups, schema/type and size validation, strict input/output sanitization (including CSV injection), audit events, explicit sync conflict resolution, additional recovery UX and safe retention/removal workflow. No guarantee these exist today.

## 6. Recovery checklist

1. Stop editing if data appears missing, profile is wrong, or storage is failing. Do not clear site data; avoid forced GitHub load.
2. Record origin, browser, profile name, source hash and last known good backup without exposing confidential details. Export existing local data if possible.
3. Copy protected backup and test restore in an isolated environment with GitHub configuration disabled; compare profile count and exact input/data/status values.
4. If recovering from GitHub, inspect intended repository and snapshots with authorization, confirm which copy wins before explicit forced load; check post-restore data. No automatic merge promises.
5. If token leaked, revoke/rotate it and inspect authorized repository activity; seek appropriate security support. If student data exposed, follow organizational incident handling procedures.
6. After recovery, recheck actual downloaded JSON/PDF/CSV and record a verified backup; restore only matching code/data-compatible versions.

See [AI Editing Protocol](AI_Editing_Protocol.md) and [Regression Test Cases](Regression_Test_Cases.md) for mandatory change and verification gates.

### r2 own-fund profile migration
Assessment version 1 remains readable. Added fields `otherExtraCostBDT`, `arrivalAlreadyPaidBDT`, `ownPolicyLegacy`; `depositSource` fixed own, `arrivalReserveBDT` recomputed (not an independently entered expense). For old backups without new fields, clear prior budget confirmation, archive conflicting investor/separate source and manual reserve, switch previously investor-paid status to unknown for conservative assessment. Reconcile against actual own bank balances/payment records; legacy source/status/reserve remain archived in the profile. New blank profile resets additions; duplicate preserves selected data. User-owned exports stay private.

### r3 opt-in migration
Two new stored fields: `includeOtherArrivalCosts` boolean default false and `bankAlreadyPaidBDT` default zero. `arrivalAlreadyPaidBDT` now refers only to selected non-bank expenses; its value is ignored while unchecked. R2 records missing the new checkbox field default unchecked and clear source reconciliation; nonzero old aggregate paid is archived in `ownPolicyLegacy.previousAggregatePaid` and reset rather than guessed. Re-enter actual bank/optional paid amounts and confirm choice against records. New students reset both fields; duplicates preserve them. No data/credentials uploaded for testing.
