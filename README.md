# StudyPermit — Documentation entry point

**Documentation release:** 2027-01-02.r4 · Prefilled GitHub connection identity  
**Application:** Canadian Study Permit Sponsor Financial Assessment  
**Authoritative application file:** `index.html` (one self-contained HTML5 application)  
**Source fingerprint (SHA-256):** `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6`  
**Source size:** 808,252 bytes; 2,916 physical lines. Repository release r4.

## Repository source compatibility — read before editing

The repository entry point `index.html` now matches the documentation SHA-256 above. It preserves the r3 financial model and its approved optional-other-expense rule. Tuition and bank upfront use own listed funds; other arrival estimates reduce own funds only when the Yes checkbox in Section 04 is selected. Default unchecked is unconfirmed; confirm the separate arrangement when applicable. Independent bank/other paid amounts and legacy review prevent double counting. Investor allocation remains living only. GitHub username, repository and branch are prefilled in Settings; credentials are not embedded and explicit Save settings activates sync. Existing settings remain editable for the tab. Previous repository code is retained in Git history. Verify the actual checkout hash before relying on any line number.

Read [AGENTS.md](AGENTS.md) before editing. Use [tests/regression.py](tests/regression.py) for browser regression; [latest results](tests/latest_results.json) record 231 passed, zero failures. Instructions: [tests/README.md](tests/README.md).

## Read this first

These nine Markdown files document the current matching application source. They contain no real student records or credentials. Historical audit entries are retained with their historical hashes. Use the repository checkout for the exact current source. Earlier Library ZIP files are historical; the current repository docs supersede their line coordinates. Recompute the current hash before edits; never assume a future checkout matches these indexes.

| File | Purpose | When to use it |
|---|---|---|
| [README.md](README.md) | Start here; release and handoff | Every new AI/developer session |
| [StudyPermit_HTML5_Code_Architecture_Index.md](docs/StudyPermit_HTML5_Code_Architecture_Index.md) | Exact UI/DOM IDs, script boundaries, functions, listeners, CSS blocks, data contracts | Locate the precise code |
| [StudyPermit_HTML5_Change_Impact_Index.md](docs/StudyPermit_HTML5_Change_Impact_Index.md) | I-01–I-60 issue router and dependent zones | Decide what to edit vs verify |
| [StudyPermit_HTML5_Verification.md](docs/StudyPermit_HTML5_Verification.md) | Historical test evidence and remaining limitations | Compare previous results |
| [AI_Editing_Protocol.md](docs/AI_Editing_Protocol.md) | Strict patch boundaries and completion gates | Give this to any AI before editing |
| [Business_Rules.md](docs/Business_Rules.md) | Financial, timing, UI and report contracts | Any calculation/content change |
| [Regression_Test_Cases.md](docs/Regression_Test_Cases.md) | Repeatable fixtures, expected values, release checklist | Before and after any edit |
| [Changelog_and_Version_History.md](docs/Changelog_and_Version_History.md) | Source revisions, fingerprint, rollback, release process | Version or track a change |
| [Data_Management_and_Security.md](docs/Data_Management_and_Security.md) | Student records, browser/GitHub storage, import/export, privacy | Any profile, data or deployment change |

**Historical evidence:** the verification document preserves earlier Slate Blue & Coral and Graphite & Copper audit entries; the final r4 release entry identifies the currently tested source and exact new fingerprint.

## Recommended folder layout

```text
financial-assessment/
  index.html                     # existing repository entry point
  README.md                      # this guide + baseline compatibility notice
  AGENTS.md                      # repository-wide AI workflow
  docs/                          # eight companion documentation files
  releases/                       # optional immutable prior release copies
  tests/                          # executable regression suite and evidence
```

Keep student backups outside the code/documents folder in protected storage. Never commit student files or credentials alongside publicly hosted application code. The app is intentionally a single self-contained HTML file; a change of architecture or split into several sources requires separate approval.

## AI maintenance workflow

1. Supply the actual HTML and README, editing protocol, architecture index and impact index. Include business rules for numeric changes, data/security for profile changes, regression tests and verification for all release claims.
2. Verify SHA-256 before relying on line numbers. In PowerShell: `Get-FileHash .\index.html -Algorithm SHA256`. In a POSIX shell: `sha256sum index.html`.
3. Match the issue to an impact ID (I-01–I-60), then find the precise DOM/function anchor and edit only its owner.
4. Inspect dependent calculations, views, reports and storage without automatically changing them.
5. Fix, run scoped and retained-feature tests, review minimal diff, update affected documentation/fingerprint, and return tested source as a new release.
6. If the source, documentation and user instruction disagree, pause and report the difference. Do not silently normalize business rules. Latest explicit user approval controls the requested change; source reflects implemented behavior; historical verification is evidence only.

## Copyable issue handoff

```text
PROJECT: StudyPermit Financial Assessment
SOURCE FILE / SHA-256: [actual filename and hash]
ISSUE ID: [I-xx if known, or ask AI to identify]
SECTION / UI LABEL / DOM ID: [if known]
PROBLEM: [what is wrong]
STEPS TO REPRODUCE: [with synthetic data]
ACTUAL RESULT:
EXPECTED RESULT:
SCOPE: Change only the owning code and strictly necessary dependencies.
PROTECTED: Financial formulas, unrelated features, stable DOM IDs, themes,
mobile/desktop, JSON/GitHub schema and exports unless specifically in scope.
TEST: Reproduce before; verify after; regression-test related and unrelated flows.
DELIVER: Changed HTML, short diff summary, exact anchors, test evidence,
known limitations and updated docs if applicable. Do not auto-publish or commit.
```

For example, “The Savings-only choice still shows FDR inputs” maps to the approved Problem #01 and the relevant I-09/I-10 product-split routes in the impact index: locate the actual routing rows before editing. The check list includes FDR-only/Both, numeric effects, data migration and exports, but those zones should not be changed without need.

## Release confidence and limits

Current regression executed 231 assertions successfully with zero failures on Chromium 158.0.8127.0. Actual PDF/CSV/JSON downloads saved to the isolated test workspace and parsed. The r3 optional-cost policy is unchanged; raw model, rendered data and serialized assessment match r3; PDF text and page pixels match, CSV is byte-identical. Live student-profile GitHub testing uses a mock API only; actual user browser and physical Android/iPhone/Safari remain open. Formal W3C validation is not claimed. The executable suite lives in tests/regression.py.

All figures are the application's internal planning assumptions. They are not a current official immigration, banking, tax or wage determination. Use authoritative updated information and approval before changing these assumptions.
