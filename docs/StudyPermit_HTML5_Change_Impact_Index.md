# StudyPermit HTML5 — Change Impact Index

Source: index.html
SHA-256: 2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6
Companion: StudyPermit_HTML5_Code_Architecture_Index.md — current exact DOM IDs, lines and functions.

This supersedes the trial index. I-01–I-44 retain original logical issue meanings; I-45–I-61 extend the router; user-reported Problems #01–07 are a different sequence. Before another patch verify fingerprint and locate exact anchor, not historical lines.

## Approved changes

| Problem | Resolution | Primary zones | Verify |
|---|---|---|---|
| #01 | Savings only hides/disables FDR; FDR only hides/disables Savings; inactive values excluded | UI-S03B CALC-03/04/05 DISPLAY-01 | Funding, state, arrival, exports |
| #02 | Separate amounts, dates, tenure, access, receipt, maturity/remaining days; Auto Both savings share and FDR residual | UI-S03B DATE-01 CALC-03/04/05/06 | JSON migration, CSV product rows, reports |
| #03 | Keyboard and mouse arithmetic; date tab native inputs | UTIL-01 | Main form unchanged |
| #04 | Per-product selected access guidance and expandable options | UI-S03B DATE-01 CALC-03 | Current/projected |
| #05 | Planned own deposit default, no receipt default, remove repayment-specific logic/status/outputs; funding agreement retained | STATE-01 CALC-02/03/05/09/12/13 REPORT-01/02/03 | Paid historical profiles, finances, reports |
| #06 | Classic Ivory, Sage & Teal, and Graphite & Copper device setting | THEME-01 CSS | Desktop/mobile, print/PDF |
| #07 | Dashboard + accordion, nested 03A/B/C, bottom collapse and table hints | MOBILE-01 CSS | Desktop/print, state, export |

## Issue router

EDIT only the owning code when the issue requires it. INSPECT/VERIFY related zones; do not automatically edit all downstream code. Use companion exact locations.

| Issue | Problem | EDIT anchor / zone | INSPECT / VERIFY |
|---|---|---|---|
| I-01 | Student details/duration | #section01; syncTuitionMode | CALC-01 STATE-01 reports |
| I-02 | Tuition/custom tuition/scholarship | CALC-01 calculate | Target, allocation, income, exports |
| I-03 | Living baseline | #living PLANNING_CONFIG applyAssessment blank | Defaults, target/annual gap, reports |
| I-04 | Funding method A/B | CALC-03 targetCAD | Dates, allocation, income, report |
| I-05 | Intake/deadlines/maturity | DATE-01 fundingDates/maturityDate/renderIntake | CALC-05/06/12, readiness |
| I-06 | Sponsor count/relationship | #sponsorCount parentRules | Accounts/tax/report keys |
| I-07 | Sponsor accounts add/remove/edit | SPONSOR-01 renderSponsorPanels/accountTotals | Stable IDs, state, target, docs |
| I-08 | Savings target diagnostics | #savingsTarget updateAccountSummary | Not program liquid target |
| I-09 | Investor auto/manual amount | CALC-03 #loanMode/#bankLoanAmount/#savAmount/#fdrAmount | Active product sum, dates, state migration |
| I-10 | FDR/Savings/Both and Savings terms | UI-S03B CALC-03/04 supportPlan | Hide/disable, active eligibility, cost |
| I-11 | FDR rates, margin, charge/profit | CALC-05 FDR panel | Net deposit/refund, report |
| I-12 | Product receipt/access/term and help | DATE-01 supportPlan/supportEligible/supportCurrent; investorAccess/savAccess investorReceived/savReceived | Current/projected/qualified; no repayment gate |
| I-13 | Liquid fund totals and status | CALC-06 #liquidRows | Upstream target, own and investor |
| I-14 | FX blank/fallback/live/manual | CORE-01 JS02 #fx | All BDT, async guard, exports |
| I-15 | Own-only deposit timing/target | CALC-02/03 #depositSource/#depositStatus/#tuitionPaid | PlannedOwn / paid / paidBefore, own-only migration, no duplicate reserve |
| I-16 | Automatic own cost reserve | FN-OWN-01 / CALC-02 / #arrivalReserveBDT / #arrivalAlreadyPaidBDT / #otherExtraCostBDT | Own availability, sizing, allocation, report |
| I-17 | Arrival expenses | CALC-10 #section05 | Cost defaults, refusal and report |
| I-18 | Refusal/refund | CALC-10 #refusalFee | Conditional payment/refund |
| I-19 | Own-only tuition first; investor living only | CALC-07 allocate/need | Same ordering A/B; remaining academic gap and income |
| I-20 | Funding shortfall | CALC-07 #section10 | C09, overview and report |
| I-21 | Income source/tenants/period | INCOME-01 incomeAnnual/renderIncomeList | Tax, state, docs |
| I-22 | Tax/sponsor age/gender/override | estimateTax CALC-08 parentRules | Gross solver, actual tax, report |
| I-23 | Family costs/children | CALC-08 #familyPeriod/#childrenCount | C09, reports, invalid input |
| I-24 | Required income/carry-forward | CALC-09 needYear/solve | Academic need, tax, family |
| I-25 | Investor repayment | RETIRED by user; separate HTML owns any future repayment system | Do not reintroduce repayment-specific language, fields or formulas here |
| I-26 | Financial overview | CALC-11 #overviewSummary | Fix data owner, not rounded display |
| I-27 | Warnings/readiness | CALC-12 REPORT-02 | Conditional planning vs genuine receipt and documents |
| I-28 | Student work | WORK-01 #sectionWork workResult/drawWork | CSV; never sponsor income |
| I-29 | Student documents | REPORT-01 studentRules REPORT-02 | Key/status, screen/PDF |
| I-30 | Sponsor, income, account, investor docs | REPORT-01/02 | Applicable/verified, stable keys |
| I-31 | Doc status persistence | REPORT-02/03 docStatus data-doc-key | Profile round trip, duplicate/reset, exports |
| I-32 | Checklist/guide content | REPORT-03 blocks(r,mode) | Screen, PDFs, raw model |
| I-33 | PDF pagination/layout/name | PDF-01 makePdf | A4, 3 modes, rendered output |
| I-34 | PDF download button | PDF-01 reportExportButtons | Blob, filename, download event, retry/open |
| I-35 | Browser print | PRINT-01 openPrint/pickModal | Print selection/cleanup, separate jsPDF |
| I-36 | CSV | CSV-01 __R fundingParts rows | Values, quoting, doc status |
| I-37 | Student profile actions | PROFILE-01 acts/paint/capture | JSON, state, local/remote race |
| I-38 | Save/dirty/reset | PROFILE-01 capture/blank/queued | Local draft vs GitHub save |
| I-39 | JSON single/master | STATE-01 collect/apply, PROFILE-01 import/export | Legacy amount/access migration and docs |
| I-40 | GitHub config/sync | JS03 api/saveSelected/loadNewest | Mock API before real operations |
| I-61 | Prefilled GitHub identity | GITCFG-01 / JS03 CONFIG, cfg, form initialization | Keep active config disconnected until explicit Save settings; remembered token, alternate editable destination, no token export, no financial impact |
| I-41 | Mobile dashboard/accordion | MOBILE-01 groups/apply/go/fromHash, data-ac-panel/fund/close | Shared DOM/state, desktop resize and print |
| I-42 | Desktop sidebar/settings | JS05 route UI-SHELL CSS | Mobile map and cards |
| I-43 | Calculator keyboard/mouse/date | UTIL-01 openCalculator/evaluateExpression, scoped keydown | Main form unaffected |
| I-44 | Visual styling | Relevant CSS, DISPLAY-01 | Screen/print/mobile; no formula edit |
| I-45 | Device theme preference | THEME-01 setAppTheme; study_permit_display_theme_v1 | Student data unaffected; PDF standard |
| I-46 | HTML5 structure/style location | Document doctype, meta, head styles | Preserve real source DOM, all 10 scripts (including UI-only JS00), CSS cascade and print; no full financial-engine rewrite |
| I-47 | Micro-animation and read-only contextual help | UX-01 / CSS-22 / JS00; data-help-for | Reduced-motion, print, keyboard, touch, direct labels and raw state. Private counselor notes remain out of scope. |
| I-48 | Neutral highlight color does not follow the selected theme | THEME-02 / CSS-21 `#theme-highlight-tokens`; edit tokens for the selected palette | Tuition and generated total rows, arrival/work tables, neutral overview/income states, report KPI, readonly inputs; compare all themes, preserve red/amber/green semantics, raw values and print/PDF |
| I-49 | Replace the third display palette | THEME-01 / CSS-20 (graphite); THEME-02 highlight tokens; dropdown and setAppTheme | Legacy device theme migration, unchanged Ivory and Sage, screen vs print and model/export invariance |
| I-50 | Save and export status | NOTICE-01 JS00 / JS01 CSV / JS03 JSON & floatingSave / JS06 print / JS09 PDF | Confirm downloaded file opens, do not claim OS save solely from click; remote and local distinguished. |
| I-51 | Local storage read/write failure | STORE-02 JS03 read/write/persist and saveSelected | Preserve corrupt raw storage, visible warning, JSON backup, no false local success. |
| I-52 | Remote save or load partial failure | JS03 saveSelected/putMaster/loadNewest / NOTICE-01 | Mock authorized API; preserve local data; student vs master partial failure. |
| I-53 | Mandatory own-funded tuition and bank upfront; other expenses opt-in | CALC-02/07 and FN-OWN-01; `#depositSource`, `ownBankCosts` | Proof target vs actual spending, own-only allocation, no refund counted as available |
| I-54 | Separate paid bank/selected other reflected / additional unlisted cost | UI-S04 `#arrivalAlreadyPaidBDT`, `#bankAlreadyPaidBDT`, `#otherExtraCostBDT`, `#arrivalReserveBDT` | Cap paid amount; do not double count deposit, costs or FDR charge |
| I-55 | Automatic amount includes own bank reserve | `sizeInvestorForTarget`, CALC-03 | All products, integer fixed point, conservative warning, eligibility distinct |
| I-56 | Additional own funds / total extra requirement | CALC-02/07/10/11/13, `#ownFundingPlan`, `#ownMandatoryGapDisplay`, `#totalExtraFundingDisplay` | Actual/current vs projected, overlap, own-only gap, CSV/PDF/screen, readiness, annual income |
| I-57 | Legacy profile own-source migration | STATE-01 applyAssessment, PROFILE-01 blank, `#ownPolicyLegacy` | Preserve data and archive old conflicting facts, review paid status, reset new fields, no duplicate manual reserve, save/restore |
| I-58 | Other arrival expense funding choice | UI-S04 `#includeOtherArrivalCosts`, CALC-02 `selectedOtherReserve` | Default unchecked; estimate remains visible, no deduction until tick; confirmation distinguishes arranged vs unknown |
| I-59 | Independent bank and optional paid/reflected reserves | `#bankAlreadyPaidBDT`, `#arrivalAlreadyPaidBDT`, FN-OWN-01/CALC-02/03 | Separate cap, auto sizing, no cross-offset, hidden inactive paid amount ignored |
| I-60 | Legacy migration and optional-cost reporting | STATE-01 applyAssessment, PROFILE-01 blank, CALC-10/13, REPORT-03 | Reset old confirmation and archive old aggregate paid, CSV/PDF/JSON, all themes/mobile |

## HTML5/theme revision
- Existing HTML already had HTML5 doctype and native modern form elements. Retained DOCTYPE, lang, charset, viewport and semantics; moved all eight body stylesheet blocks into head, preserving original 19-block cascade. Added 20th screen-only palette style and theme-color metadata.
- Settings / Display theme / Graphite & Copper replaces the former Slate Blue & Coral entry. Approved colors #303841, #52606D, #EBD9CE, #F8F5F2, #B77952. Copper is an accent and totals use copper tint. Legacy glacier preference automatically migrates to graphite; existing device setting key, private assessment fields and generated PDF design unchanged.
- Micro animations and read-only field help implemented in the current UX release after approval. Private counselor notes are still not implemented. Suggested later: 120–180 ms restrained transitions, reduced-motion/media-print fallback, contextual nonblocking information using details/popover, a dedicated student-specific counselor notes dialog, persistence and opt-in report/JSON sharing.

## Neutral highlight correction (2027-01-01)

- Classic Ivory: soft gold #F4EEDD. Sage & Teal: sage green #D4E9DB. Graphite & Copper: copper tint #EBD9CE. Foreground/secondary text and dividers match each theme.
- A separate final screen-only CSS block fixes legacy inline ivory totals without changing any JavaScript, DOM element IDs, profile state, calculations or PDF logic. Edit this one block for future highlight color changes. Preserve semantic warnings, errors and success colors.

## Invariants

- Use same raw CAD/BDT conversion and distinguish planned vs paid; planned own deposit remains in funding target. Distinguish current vs projected and qualifying funds.
- Manual Both: sum Savings/FDR entries. Auto Both: savings share capped by total; FDR residual. Single-product mode excludes inactive fields. Contract maturity vs 180-day holding separate.
- Unknown access is conditional projection only, not current. Active product receipt plus eligibility required for current availability. Agreement confirming genuine study-use funding retained. Accurate documentation source/availability required.
- Annual gross solver academic expenses only; no separate investor repayment scenario. Student work income separate. Report and CSV use raw model; theme screen-only.
- Preserve profile JSON v1 migration: old total/portion → explicit product amounts; global old access and receipt → savings values if absent; retire old repayment status keys; preserve existing profile identity and ordinary own-paid history; archive incompatible legacy investor-paid status and require review rather than treating it as own payment.
- All tuition and mandatory bank upfront are own-funded; other arrival expenses are opt-in, excluded by default. Proof target remains separate; planned deposit not deducted until paid. Own tuition-first allocation is identical A/B; investor living only. Gaps overlap.
- Preserve one DOM tree; do not duplicate field IDs or engine across desktop/mobile.

## AI patch prompt

Provide exact final HTML plus both MD files, issue and expected input/output. Verify SHA and anchors; match Issue ID and identify EDIT, INSPECT/VERIFY, DO NOT TOUCH. Reproduce with isolated fixture, keep unrelated code and saved data intact. Do not regenerate entire HTML or hard-code display values. Test raw values and downstream exports, profile restore and desktop/mobile. Mock remote; don't alter real GitHub data merely for testing. Deliver updated HTML, changed-zone diff, tests/limitations and refreshed indices/fingerprint.

## Reference fixtures

- Four years × CAD 27,000, Y1 scholarship CAD 1,000, living 23,448/year: net tuition 107,000, program 200,792, target A 130,448/B 99,896. B × 86.991 = BDT 8,690,052.936. With qualifying own 2,700,000, 3m FDR and 2m Savings manual and optional expense checkbox explicitly checked, estimated other costs 637,442.885; own target basis 2,062,557.115; projected own balance after planned CAD10k deposit 1,192,647.115; full mandatory own gap 7,245,479.885. Auto Both with 2m Savings produces 6,808,329 BDT. Planned deposit does not lower target.
- 3m FDR, 2m Savings, 9m: total 5m; FDR margin 300k, charge 60k, net deposit 240k, 8.5% gross annual profit and 10% tax → 17,212.50 profit; maturity 257,212.50. Savings margin 195k, duty 6k, upfront 201k. Internal assumptions only, verify bank terms.
- 1 Dec 2026 opening, 28 Dec 2026 assessment: held 27 days, 153 remaining, holding maturity 30 May 2027; 9-month contract 1 Sep 2027.
- Work defaults 1,830 hours × 16.40 = CAD 30,012; at CAD 20 = CAD 36,600.
- Retest all modes and independent eligibility/date/receipt, both deposit states, legacy imports, document statuses, theme, keyboard, mobile 320–760px, desktop, actual PDF/CSV blobs and content. Device save and remote access limitations explicitly report.

See StudyPermit_HTML5_Verification.md for test results.


## UX release: 2027-01-01.r1
Screen-only motion/help/notifications, actual local persistence error handling and remote partial-save messages. Historical r1 code synchronized to Graphite & Copper baseline then minimally patched. Do not change the model or storage schema to edit UX. See verification for exact tested hash and limitations.

## Historical r2 own-funding release
I-53–I-57 are the new mandatory policy routers. Prior options permitting investor/separate-source tuition and manually entered arrival reserve are superseded. Review old backups before relying on recalculated figures. Preserve all unrelated rules, dates, rates, profile IDs, theme, calculator and export mechanics.

## Historical r3 — optional other arrival expenses
I-58–I-60 extend the existing own-cost policy. Preserve own tuition and bank upfront, but no optional expenses reserved until Yes is selected. Source confirmation and fee verification remain distinct; older profiles require confirmation again. Do not mix bank and non-bank already-paid amounts.

## Current r4 — prefilled GitHub identity
I-61: edit only JS03 CONFIG, inactive cfg, form initialization and relevant guidance. Verify settings Save, check/load, manual and idle sync with mock API; preserve token storage preference and no automatic startup connection. No financial, theme, export or schema changes.
