# StudyPermit — Documentation entry point

**Documentation release:** 2027-01-01 · current approved Graphite & Copper revision  
**Application:** Canadian Study Permit Sponsor Financial Assessment  
**Authoritative application file:** `index_final_html5.html` (one self-contained HTML5 application)  
**Source fingerprint (SHA-256):** `5B9CA03051868A18927AF85FA1D294FC97F20260BE29798451C3E41D21673E26`  
**Source size:** 774,682 bytes; 2,731 physical lines. Library version 2.

## Repository source compatibility — read before editing

This repository's live entry point is `index.html`. The documentation package was written against the separately retained, approved Graphite & Copper source `index_final_html5.html` with the baseline fingerprint above. At the documentation import (2027-01-01), main commit `cdfaf4de2511edca69e70766fc4d75c597a0c578` contained an `index.html` Git blob `21e4f916274ae95ec5a3b0a2a0a299917d1702fe` of 771,517 bytes. It differs from the documented 774,682-byte source (baseline Git blob `2c126789b32df3b74264764a177ec459b6b56d5d`).

**Do not treat the current repository HTML as identical to the documented baseline.** The documentation-only import deliberately preserves the existing application. Before applying a patch, compare the current HTML to the baseline, confirm the desired version, and re-anchor the relevant indexes. Never silently replace the live HTML to force a match. Historical verification applies only to its stated source fingerprints.

Read [AGENTS.md](AGENTS.md) before editing; it defines repository-wide maintenance guardrails.

## Read this first

These nine Markdown files form a maintenance package for the **same** approved application source. They contain no real student records or credentials. The existing three indexes/audit are retained byte-for-byte; the six new operating documents supplement them. The original ZIP is documentation only: retain a separate verified copy of the matching HTML privately. Do not assume a newer GitHub file, differently named HTML or a locally edited HTML matches these indexes.

| File | Purpose | When to use it |
|---|---|---|
| [README.md](README.md) | Start here; release and handoff | Every new AI/developer session |
| [StudyPermit_HTML5_Code_Architecture_Index.md](docs/StudyPermit_HTML5_Code_Architecture_Index.md) | Exact UI/DOM IDs, script boundaries, functions, listeners, CSS blocks, data contracts | Locate the precise code |
| [StudyPermit_HTML5_Change_Impact_Index.md](docs/StudyPermit_HTML5_Change_Impact_Index.md) | I-01–I-49 issue router and dependent zones | Decide what to edit vs verify |
| [StudyPermit_HTML5_Verification.md](docs/StudyPermit_HTML5_Verification.md) | Historical test evidence and remaining limitations | Compare previous results |
| [AI_Editing_Protocol.md](docs/AI_Editing_Protocol.md) | Strict patch boundaries and completion gates | Give this to any AI before editing |
| [Business_Rules.md](docs/Business_Rules.md) | Financial, timing, UI and report contracts | Any calculation/content change |
| [Regression_Test_Cases.md](docs/Regression_Test_Cases.md) | Repeatable fixtures, expected values, release checklist | Before and after any edit |
| [Changelog_and_Version_History.md](docs/Changelog_and_Version_History.md) | Source revisions, fingerprint, rollback, release process | Version or track a change |
| [Data_Management_and_Security.md](docs/Data_Management_and_Security.md) | Student records, browser/GitHub storage, import/export, privacy | Any profile, data or deployment change |

**Important historical nuance:** the verification document's title still mentions Slate Blue & Coral because it preserves earlier audit evidence. Its final “Third-theme replacement” entry and current fingerprint describe the current Graphite & Copper release. Read chronologically; do not treat historic test totals as new executions.

## Recommended folder layout

```text
financial-assessment/
  index.html                     # existing repository entry point
  README.md                      # this guide + baseline compatibility notice
  AGENTS.md                      # repository-wide AI workflow
  docs/                          # eight companion documentation files
  releases/                       # optional immutable prior release copies
  tests/                          # optional future automated regression scripts
```

Keep student backups outside the code/documents folder in protected storage. Never commit student files or credentials alongside publicly hosted application code. The app is intentionally a single self-contained HTML file; a change of architecture or split into several sources requires separate approval.

## AI maintenance workflow

1. Supply the actual HTML and README, editing protocol, architecture index and impact index. Include business rules for numeric changes, data/security for profile changes, regression tests and verification for all release claims.
2. Verify SHA-256 before relying on line numbers. In PowerShell: `Get-FileHash .\index_final_html5.html -Algorithm SHA256`. In a POSIX shell: `sha256sum index_final_html5.html`.
3. Match the issue to an impact ID (I-01–I-49), then find the precise DOM/function anchor and edit only its owner.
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

Prior audits reported theme checks, targeted functional tests, and generated PDF/CSV bytes. Browser download events were observed, but OS-level saves were canceled by the test environment; full actual file-saving verification, a live GitHub round-trip, physical phone/Safari testing and formal W3C conformance remain open. This documentation-only release adds a repeatable manual/automation-ready test specification, not new browser test results or an executable suite.

All figures are the application's internal planning assumptions. They are not a current official immigration, banking, tax or wage determination. Use authoritative updated information and approval before changing these assumptions.
