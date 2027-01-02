# StudyPermit HTML5 — Verification and historical evidence

Current source: index.html. SHA-256: 2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6
Prior approved Graphite & Copper source: 5B9CA03051868A18927AF85FA1D294FC97F20260BE29798451C3E41D21673E26
Prior neutral-highlight revision: 6FB998B398D5C25AB13197051151BC0F385D358F0C472C2AE0DD257A9B6DDF45
Previous HTML5 revision (historical evidence below): 61C12013065C66EF053BF3C5D787E3F06896E032492B45531DCB23C0C06C2A7C
Previous final: 2AE6B8317BB14334F9DE9E0C3E216572A52533828C0B9476E763F4C2DCC774A1 (unchanged).

## Historical HTML5 and Slate Blue & Coral changes

The existing file already declared HTML5 and used HTML5 form and dialog elements. This revision is a targeted standards-oriented cleanup, not a rewrite. All eight body stylesheet blocks moved to head, all 19 original styles preserved in exact order; one additional screen-only theme stylesheet. Existing document lang, charset, viewport and doctype retained; added theme-color. Only JS03 changes (display-theme dropdown and device persistence). All 208 static IDs preserved in the same order. HTML5 standards mode CSS1Compat verified; full formal W3C validation not claimed.

Slate Blue & Coral uses user palette #495867, #577399, #BDD5EA, #F7F7FF, #FE5F55 with light surfaces and contrast-safe text; coral primarily accent. Theme device preference preserved on reload; no student schema changes. Prior Ivory and Sage modes retained.

## Regression

143 passed, 0 failed. Targeted 79; mobile/retained result regression 64. No JavaScript page exceptions, no whole-page mobile overflow across tested 320–760px. Raw and formatted calculation data unchanged during theme switch. All seven earlier corrections still tested.

## Exact export comparison (prior final vs new Slate theme)

| Export | Pages | Text identical | Render pixels identical | Download event | OS save |
|---|---:|---|---|---|---|
| checklist | 4 | true | true | true | Blocked/canceled by test browser |
| guide | 3 | true | true | true | Blocked/canceled by test browser |
| both | 7 | true | true | true | Blocked/canceled by test browser |
| CSV | — | Byte-identical true | — | true | Blocked/canceled by test browser |

Identical fixture and frozen date; actual generated blob bytes inspected, PDF text and page render pixel comparison passed at scale 1. File generation and browser download initiation worked; the OS save limitation is still present in the automation environment. Real GitHub, physical phone/Safari and full conformance validation not performed.

## Targeted checks

| # | Check | Result |
|---:|---|---|
| 1 | New draft default own source | PASS |
| 2 | New draft deposit planned | PASS |
| 3 | Both receipt controls default false | PASS |
| 4 | Manual Both total BDT | PASS |
| 5 | Both amounts separated | PASS |
| 6 | Own planned deposit target unchanged | PASS |
| 7 | Target raw BDT | PASS |
| 8 | Projected own target no unpaid deduction | PASS |
| 9 | Current funds exclude future investor | PASS |
| 10 | Projection includes signed product funds | PASS |
| 11 | FDR margin | PASS |
| 12 | FDR service charge | PASS |
| 13 | FDR net refundable | PASS |
| 14 | FDR profit after tax | PASS |
| 15 | FDR maturity value | PASS |
| 16 | Savings 13% 9-month margin | PASS |
| 17 | Savings excise duty x2 | PASS |
| 18 | Savings upfront | PASS |
| 19 | 180-day maturity | PASS |
| 20 | Elapsed holding days | PASS |
| 21 | Remaining holding days | PASS |
| 22 | Contract maturity | PASS |
| 23 | Contract remaining days | PASS |
| 24 | Separate product panels visible | PASS |
| 25 | Both amount fields editable | PASS |
| 26 | Combined amount read-only | PASS |
| 27 | Manual FDR change recomputes total | PASS |
| 28 | Savings only hides FDR panel | PASS |
| 29 | FDR inactive inputs disabled | PASS |
| 30 | Savings only amount | PASS |
| 31 | Savings only projection ignores hidden FDR fields | PASS |
| 32 | Savings only products | PASS |
| 33 | No FDR warnings in Savings only | PASS |
| 34 | FDR only hides Savings | PASS |
| 35 | FDR only ignores stale savings | PASS |
| 36 | FDR only products | PASS |
| 37 | Savings fields disabled | PASS |
| 38 | Auto B total ceil gap | PASS |
| 39 | Auto split savings + residual FDR | PASS |
| 40 | Auto FDR amount read-only, Savings editable | PASS |
| 41 | Auto savings capped at total | PASS |
| 42 | Auto cap no second counting | PASS |
| 43 | Cap warning shown | PASS |
| 44 | Savings below valid limit excluded | PASS |
| 45 | Locked savings after intake excluded; FDR unaffected | PASS |
| 46 | Savings 180-day threshold after cutoff | PASS |
| 47 | Future start holding elapsed zero | PASS |
| 48 | Only FDR received currently | PASS |
| 49 | Unknown access excludes current FDR, includes savings | PASS |
| 50 | Signed funding agreement still required | PASS |
| 51 | Explicit historical paid deposit target compatibility | PASS |
| 52 | Existing pre-payment balance adjusted once | PASS |
| 53 | Legacy FDR principal migrated | PASS |
| 54 | Legacy both split migrated | PASS |
| 55 | Legacy access migrated independently | PASS |
| 56 | Profile round-trip new product fields | PASS |
| 57 | Legacy repayment fields absent from active saved schema | PASS |
| 58 | Raw calculation excludes repayment | PASS |
| 59 | Screen and checklist exclude repayment wording | PASS |
| 60 | Income summary excludes repayment wording | PASS |
| 61 | Keyboard parentheses, decimal and multiplication | PASS |
| 62 | Keyboard divide subtract equals | PASS |
| 63 | Backspace keyboard | PASS |
| 64 | Delete clear | PASS |
| 65 | Escape closes calculator | PASS |
| 66 | Mouse still works | PASS |
| 67 | Sage theme applied | PASS |
| 68 | Sage survives reload | PASS |
| 69 | New palette theme applied | PASS |
| 70 | Palette meta browser chrome | PASS |
| 71 | Palette Slate variable | PASS |
| 72 | Palette Coral variable | PASS |
| 73 | Palette theme survives reload | PASS |
| 74 | Document in HTML5 standards mode | PASS |
| 75 | All stylesheets located in head | PASS |
| 76 | Ivory restored | PASS |
| 77 | Both product panels remain reachable on mobile | PASS |
| 78 | Both mobile no page overflow | PASS |
| 79 | No runtime exceptions | PASS |

## Mobile/regression checks

| # | Check | Result |
|---:|---|---|
| 1 | Retained raw academic/funding/arrival calculations equal baseline | PASS |
| 2 | Retained formatted calculations equal baseline | PASS |
| 3 | All unmodified assessment field identities retained | PASS |
| 4 | Unchanged student/sponsor document rules and status preserved | PASS |
| 5 | Dashboard visible and profile toolbar accessible | PASS |
| 6 | Dashboard target synchronized after programmatic load | PASS |
| 7 | Dashboard student opens correct accordion | PASS |
| 8 | One open primary panel (student) | PASS |
| 9 | Dashboard fund opens correct accordion | PASS |
| 10 | One open primary panel (fund) | PASS |
| 11 | Dashboard cost opens correct accordion | PASS |
| 12 | One open primary panel (cost) | PASS |
| 13 | Dashboard allocation opens correct accordion | PASS |
| 14 | One open primary panel (allocation) | PASS |
| 15 | Dashboard income opens correct accordion | PASS |
| 16 | One open primary panel (income) | PASS |
| 17 | Dashboard result opens correct accordion | PASS |
| 18 | One open primary panel (result) | PASS |
| 19 | Dashboard work opens correct accordion | PASS |
| 20 | One open primary panel (work) | PASS |
| 21 | Dashboard report opens correct accordion | PASS |
| 22 | One open primary panel (report) | PASS |
| 23 | Dashboard actions opens correct accordion | PASS |
| 24 | One open primary panel (actions) | PASS |
| 25 | All 11 accordion headers available | PASS |
| 26 | Target visible after direct accordion navigation | PASS |
| 27 | Tuition edit retains identical recalculation | PASS |
| 28 | Tuition value retained across collapse | PASS |
| 29 | 03A sponsor inputs only | PASS |
| 30 | Add sponsor account works | PASS |
| 31 | Remove sponsor account works | PASS |
| 32 | 03B investor inputs only | PASS |
| 33 | 03C availability only | PASS |
| 34 | Nested panel reopens and holds inputs | PASS |
| 35 | Dynamic income controls visible | PASS |
| 36 | Student wage calculation updates | PASS |
| 37 | Report controls display | PASS |
| 38 | Document status remains after toggling | PASS |
| 39 | checklist PDF generated, valid A4 pages | PASS |
| 40 | guide PDF generated, valid A4 pages | PASS |
| 41 | both PDF generated, valid A4 pages | PASS |
| 42 | CSV button visually reachable | PASS |
| 43 | CSV includes calculated targets and verified docs | PASS |
| 44 | Print picker opens from action accordion | PASS |
| 45 | Print invoked from mobile | PASS |
| 46 | All print cards available despite collapsed mobile UI | PASS |
| 47 | Utility calculator modal opens | PASS |
| 48 | Calculator Escape closes | PASS |
| 49 | Drawer opens | PASS |
| 50 | Settings JSON controls visible | PASS |
| 51 | Dashboard restores from settings | PASS |
| 52 | Add/duplicate student works | PASS |
| 53 | Duplicated profile loads input field | PASS |
| 54 | Save student picker opens | PASS |
| 55 | Unconfigured remote save gives explicit warning | PASS |
| 56 | Local draft retained (no configured real GitHub) | PASS |
| 57 | Local student selection survived reload | PASS |
| 58 | Direct investor hash opens 03B nested panel | PASS |
| 59 | Direct report hash opens report | PASS |
| 60 | No whole-page horizontal overflow at 320–760px | PASS |
| 61 | Desktop restores all 10 source cards | PASS |
| 62 | Desktop hides all accordion buttons | PASS |
| 63 | Mobile restored after desktop resize | PASS |
| 64 | No JavaScript runtime errors | PASS |

## Historical design recommendations (before UX release)

- Animation: CSS transitions 120–180 ms for interaction, drawers and accordion reveal; respect reduced-motion; disable when printing. Do not animate calculated figures or rebuild form nodes. Use status messages for save/export, no blocking informational popup or auto-dismiss errors.
- Pop-up notes: contextual opt-in tips at fields and section-level counselor notes dialog; keyboard/touch and focus return; status labels, timestamp and profile/section association. Keep financial warning and mandatory info visible inline. Private counselor notes not included in student PDF by default. Agree persistence/sharing policy before storing notes in profile/JSON/GitHub.

## Neutral highlight correction — 2027-01-01

- Prior neutral-highlight fingerprint above. Added CSS-21 (THEME-02), screen only; removal of that block reconstructs the prior file byte-for-byte. All scripts and other styles untouched.
- All three palettes checked at 1280px and 390px: tuition, dynamic totals, arrival subtotals/totals, work totals, report KPI, current warning and status colors, printed computed styles and raw calculation/state equality. 77 checks passed. 79 targeted functional regression checks passed, no page exceptions.
- Verified generated PDF bytes (checklist 68,413; instructions 46,140; combined 111,770), CSV 14,098 bytes. All four raised download events; test browser OS save canceled as in the prior audit. Direct physical browser download still requires confirmation.

## Third-theme replacement — 2027-01-01

- Graphite & Copper replaces Slate Blue & Coral using approved colors #303841, #52606D, #EBD9CE, #F8F5F2, #B77952. Four exact patch points: CSS-20, third-theme token row in CSS-21, theme dropdown option and setAppTheme. Reversing all four reconstructs the preceding file byte-for-byte; physical source lines unchanged. Legacy glacier device setting migrates to graphite; no user assessment state or calculation logic changes.
- The exact current SHA-256 was previously tested on the prior environment: 86 desktop/mobile palette, legacy migration, raw calculation/state and print invariance checks passed (1280px and 390px); 79 functional regression checks passed immediately before final targeted mobile icon/label CSS refinement. PDF checklist, instructions and combined outputs and CSV generated and emitted download events. OS save was canceled by that test browser. New environment restored the verified input and reproduced the identical SHA-256. An additional local Playwright run could not start because Chromium executable was missing; no claim of a fresh successful browser run in the new environment.
- Repaired 334 historical line-range endpoints and removed three misleading CSS string fragments from the architecture index; all UI anchors and nine script boundary ranges validated against current source.

## Historical release — 2027-01-01.r1: Micro Animations, Contextual Help, Save/Export and storage reliability

- Exact current SHA-256: `3EAD152309645C3E9C8417267E3FA134F8A9360E09C53313C0934164BDAB3ED1` (792,357 bytes, 2,842 source lines). Source synchronized from the verified Graphite & Copper baseline. The prior repository HTML differed from it in the third palette, retained all computation source.
- Scoped UX-01 CSS-22 / JS00 adds short screen-only transitions, 24 read-only field-help buttons, focus return, reduced-motion and print guards, operation notifications. Preserves direct label structure after detecting and fixing an amount-in-words display regression. JS03 local read/write/persist failures become visible; unreadable profile storage is not overwritten; local vs remote save and partial master failure distinguish outcomes. JSON, CSV and PDF notification says **download requested**, never assumes OS file success.
- All calculation code, raw data and persisted assessment schema unchanged. Automated comparison of complete live raw model, report data and serialized assessment vs prior verified baseline passed. The six viewport widths (320, 390, 760, 1024, 1280, 1440) × three themes passed state, palette and overflow checks.
- Browser: Chromium 158.0.8127.0 / Playwright on isolated Linux test environment, frozen synthetic fixture 2026-12-28. Executed **158 passed, 0 failed** assertions; see [r1 test results](https://github.com/tahoshijaman-collab/financial-assessment/blob/f42a820211908c0413284b431c065b4c6359b071/tests/latest_results.json) and [r1 runner](https://github.com/tahoshijaman-collab/financial-assessment/blob/f42a820211908c0413284b431c065b4c6359b071/tests/regression.py). Checks include product branches, target/deposit, FX, receipt/agreement, calculator, mobile, keyboard/focus/reduced motion, actual file downloads and parsed outputs, local reload/duplicate/switch and JSON restore; quota denial + corrupt storage protection, mock GitHub remote save/load/failure.

| Actual downloaded output | Bytes | Status |
|---|---:|---|
| checklist.pdf | 41,567 | Saved and parsed |
| guide.pdf | 42,620 | Saved and parsed |
| both.pdf | 81,403 | Saved and parsed |
| assessment.csv | 10,357 | Saved and parsed |
| student.json | 3,044 | Saved and parsed |
| master.json | 3,618 | Saved and parsed |

PDF checklist/guide/both open successfully (2/3/5 A4 pages for this synthetic fixture); extracted text and rendered page pixels exactly equal the preceding baseline. CSV bytes exactly match. JSON single/master parse and restore. Chromium browser-print PDF and print selector tested separately. Actual user-device browser/OS download, physical Android/iPhone/Safari, and real GitHub student snapshots were not tested; mock API used only (no student-profile writes). This verification is distinct from the prior canceled-download environment. No claim of full W3C validation.

## Historical release — 2027-01-01.r2: mandatory own-funded tuition and costs

Exact source: `index.html`, SHA-256 `252C93C7997A4D62845512197F4C7D115F0AF3E2AA9E164757E43D5903D2D082` (801,651 bytes; 2,892 physical lines). Previous verified r1 SHA-256 `3EAD152309645C3E9C8417267E3FA134F8A9360E09C53313C0934164BDAB3ED1`.
- User expressly approved own funds for all tuition including deposit and all arrival/bank costs. Locked own-only source; removed separate-source planned option; automatic own reserve includes all entered non-tuition expenses and bank upfront, with explicit paid-and-reflected deduction and optional unlisted cost. Historical conflicts archived and flagged for review.
- Own tuition first across academic years, then living. Eligible investor support never pays tuition or own expenses; proof-of-funds target remains distinct and unchanged for planned deposit. Automatic sizing includes cost reserve, uses bounded iteration and warns if conservative cap used.
- Added current/by-intake upfront gap, full-program own mandatory gap, combined total including uncovered living; these overlap with academic/proof target gaps and are not additive. Screen, overview, CSV, checklist, guide and PDF use one raw model; no repayment changes.
- Browser Chromium 158.0.8127.0 / Playwright isolated Linux; frozen test date 2026-12-28. **198 automated assertions passed, 0 failed.** [r2 evidence](https://github.com/tahoshijaman-collab/financial-assessment/blob/d3816170a3900dfeeb37c62d4bd1578aae55ad09/tests/latest_results.json), [r2 runner](https://github.com/tahoshijaman-collab/financial-assessment/blob/d3816170a3900dfeeb37c62d4bd1578aae55ad09/tests/regression.py). Verified independent cost/target/shortfall oracles, paid-before/after, insufficient/ample own funds, all product auto paths, legacy review, mobile cost view, responsive themes, restored profile and exports. Prior unaffected model domains compared directly. Prior PDF/CSV changed intentionally; new own-fund amounts verified in downloaded files. Vendor jsPDF, FX, theme CSS, display adapter, calculator, mobile and remote API code unchanged; only JS00, JS01, JS03 blank defaults and JS09 report changed.

| Actual downloaded output | Bytes | Status |
|---|---:|---|
| checklist.pdf | 45,629 | Saved and parsed |
| guide.pdf | 48,622 | Saved and parsed |
| both.pdf | 91,467 | Saved and parsed |
| assessment.csv | 11,113 | Saved and parsed |
| student.json | 3,158 | Saved and parsed |
| master.json | 3,744 | Saved and parsed |

PDF checklist/guide/both have 3/3/6 A4 pages for the synthetic fixture; all parsed and own-fund problem amounts present. Browser print invoked and Chromium print PDF parsed separately. Mobile own-fund budget visually inspected; no whole-page overflow detected in 6 viewport × 3 theme checks. Physical phones, Safari, OS download policies and live student-profile GitHub sync remain untested; synthetic local/mock only. Bank/immigration inputs are planning assumptions, not externally verified rates or requirements. Legacy users should review and reconcile already-paid values before relying on updated calculations.

## Historical release — 2027-01-02.r3: other arrival costs opt-in

Exact source: `index.html`, SHA-256 `FAC62C7E871123D8E6530B12AED1588FEC8894054C6D2B0D673B028E832C8BF4` (808,018 bytes; 2,916 physical lines). Previous r2 source: `252C93C7997A4D62845512197F4C7D115F0AF3E2AA9E164757E43D5903D2D082`.

- User explicitly confirmed own funding of tuition/deposit and mandatory bank upfront. Other arrival expenses are not reserved by default. Checkbox Yes includes them; unchecked requires confirmation that separately arranged for planning readiness. Estimates remain visible regardless of choice. Independent bank-paid and optional-paid amounts, cap/warnings and old-profile aggregate migration prevent double counting.
- Exact synthetic screenshot oracle: 8,438,188.16 BDT target, 2,300,000 own, FDR only at 10% and no paid bank amount: 6,820,210 BDT bank-only support; 6,971,837 if optional arrival expenses 136,464.975 are selected. Unchecking restores bank-only amount. User/student information was not used in the fixture.
- Chromium 158.0.8127.0 / Playwright (isolated Linux, frozen 2026-12-28). **222 assertions passed, zero failed**. [r3 evidence](https://github.com/tahoshijaman-collab/financial-assessment/blob/cf249ffd27036d670adda60c3f1a96b8cc127c14/tests/latest_results.json), [r3 runner](https://github.com/tahoshijaman-collab/financial-assessment/blob/cf249ffd27036d670adda60c3f1a96b8cc127c14/tests/regression.py). Opt-in reproduces r2 raw financial consequences, except new choice metadata. Independent proof and paid reserve checks, legacy migration, mobile width/checkbox, all themes, actual PDF/CSV with both choices, JSON round-trip, save/export and mocked GitHub tested. JS02, JS04–JS08 (including vendor), themes and mobile routing untouched.
 
| Actual downloaded output | Bytes | Status |
|---|---:|---|
| checklist.pdf | 47,069 | Saved and parsed |
| guide.pdf | 51,161 | Saved and parsed |
| both.pdf | 95,446 | Saved and parsed |
| assessment.csv | 11,511 | Saved and parsed |
| guide-separate-costs.pdf | 50,978 | Saved and parsed |
| assessment-separate-costs.csv | 11,458 | Saved and parsed |
| student.json | 3,235 | Saved and parsed |
| master.json | 3,829 | Saved and parsed |

Printed PDF and all three report exports parsed. Physical Android/iPhone/Safari, user OS download policies, actual student-data GitHub sync not tested. Estimated expenses, bank terms, and proof target remain internal planning assumptions. Unconfirmed/later separate expenses are not assumed paid.

## Current release — 2027-01-02.r4: GitHub identity defaults

Exact source: `index.html`, SHA-256 `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6` (808,252 bytes; 2,916 physical lines). Prior release r3: `FAC62C7E871123D8E6530B12AED1588FEC8894054C6D2B0D673B028E832C8BF4`.

- Four JS03 lines changed; all nine remaining script blocks byte-identical; Node syntax validation passed for every script. No source line numbers shifted.
- Fresh settings prefill owner/repo/main without token or remote calls. With remembered synthetic token, local Save still local; explicit Save settings activates the prefilled mock destination, snapshots exclude credentials. Reload restores defaults and remembered token without automatic sync. Alternate test repository remains editable and existing mock save/load/partial failure/idle auto-save pass.
- Chromium 158.0.8127.0 / Playwright, frozen synthetic date 2026-12-28: **231 assertions passed, zero failed**. Complete raw model, rendered data and serialized assessment match r3. PDF checklist/guide/combined text and rendered page pixels equal r3; CSV byte-identical. Actual PDF/CSV/JSON downloads and print parsed; responsive/theme checks also pass. [Current evidence](../tests/latest_results.json), [runner](../tests/regression.py).
- No actual remote student records were written, and no real token used. Physical phones, Safari and user OS download policy remain untested. Public source metadata is not a credential; keep confidential records in private storage.
