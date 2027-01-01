# StudyPermit HTML5 — Code Architecture Index

Source: **index.html** | SHA-256: `3EAD152309645C3E9C8417267E3FA134F8A9360E09C53313C0934164BDAB3ED1` | 792,357 bytes | 2,842 physical lines. Date: 1 January 2027.

This supersedes the prior final architecture index for the HTML5/theme revision. Keep with StudyPermit_HTML5_Change_Impact_Index.md. Logical zone labels are documentation only. Exact existing DOM IDs and functions are listed below. Never use old trial line numbers for this file. After editing, verify hash, anchor and intended scope; regenerate the map.

## UI cards and anchors

| Zone | Anchor | Source line |
|---|---|---|
| UI-S01 | `#section01` | L660 |
| UI-S02 | `#sectionTarget` | L689 |
| UI-S02-TIME | `#intakeBox` | L694 |
| UI-S03A | `#section02` | L701 |
| UI-S03B | `#sectionBank` | L711 |
| UI-S03C | `#totalLiquid` | L753 |
| UI-S04 | `#section05` | L768 |
| UI-S05 | `#section08` | L798 |
| UI-S06 | `#section10` | L807 |
| UI-S07 | `#section04` | L817 |
| UI-S08 | `#section07` | L818 |
| UI-S09 | `#sectionWork` | L824 |
| UI-S10 | `#sectionReport` | L840 |
| UI-EXPORT | `#reportActions` | L840 |

## Script boundaries

| Block | Source | Purpose |
|---|---|---|
| JS00 | L571–643 | UX-01 HELP-01 NOTICE-01: screen-only helper; no financial state |
| JS01 | L850–1355 | Core model, state, calculation, CSV |
| JS02 | L1356–1420 | FX async/manual/fallback |
| JS03 | L1421–1885 | Profiles, GitHub, theme device setting |
| JS04 | L1886–2001 | Display adapter |
| JS05 | L2003–2014 | Desktop settings/hash |
| JS06 | L2016–2186 | Browser print and utility calculator |
| JS07 | L2188–2322 | Responsive dashboard/accordion |
| JS08 | L2323–2721 | Embedded jsPDF vendor — do not edit |
| JS09 | L2722–2838 | Personalized docs, shared report blocks, PDF |

## Logical calculation/workflow zones

| Zone | Responsibility | Exact anchor range |
|---|---|---|
| CORE-01 | Numeric, FX and tax helpers | L851–908; search `const $ =` |
| DATE-01 | Investor and sponsor dates/terms/current gating | L920–947; search `const DAY=` |
| STATE-01 | Assessment import/export and migration | L960–1009; search `function collectAssessment(` |
| SPONSOR-01 | Sponsor account identities and totals | L1017–1034; search `const accountTypes=` |
| INCOME-01 | Structured income and annualization | L1038–1062; search `const incomeNames=` |
| WORK-01 | Isolated student job income | L1062–1101; search `function workResult(` |
| CALC-01-TUITION | Yearly tuition/living and scholarship | L1101–1110; search `function calculate()` |
| CALC-02-DEPOSIT-OWN | Actual vs planned deposit and own funds | L1111–1124; search `const rawDep=` |
| CALC-03-TARGET | A/B target and auto/manual explicit product split | L1124–1144; search `const method=$(` |
| CALC-04-SAVINGS | Savings interest/duty, one product only | L1144–1154; search `const savBad=` |
| CALC-05-FDR | FDR margin/service/profit, separate product access, timing | L1154–1178; search `const margin=F*` |
| CALC-06-LIQUID | Current/matured/projected and qualifying target gaps | L1178–1202; search `const targetGap=Math.max` |
| CALC-07-ALLOCATION | Own then investor, yearly tuition/living buckets | L1202–1216; search `let o=own/fx` |
| CALC-08-TAX-FAMILY | Sponsor income, estimated tax, family/children | L1216–1220; search `const n2=sponsorCount()` |
| CALC-09-INCOME-NEED | Carry-forward and academic-only gross solver | L1220–1239; search `const B0=n=&gt;` |
| CALC-10-ARRIVAL | Arrival and refusal calculation | L1239–1253; search `const arrival=` |
| CALC-11-OVERVIEW | Financial overview and formatted outputs | L1253–1296; search `const titleYears=` |
| CALC-12-VALIDATION | Warnings and timeline readiness | L1296–1322; search `if(rawDep&gt;tuition[0])` |
| CALC-13-PUBLISH | Raw model and CSV-facing map | L1322–1323; search `window.__calculation={` |
| CSV-01 | CSV output including separate investor products | L1343–1351; search `$('csvBtn').addEventListener` |
| PROFILE-01 | Profile, GitHub and new device theme | L1425–1521; search `const STORE=` |
| DISPLAY-01 | Generated tables ignoring hidden summary rows | L1909–1947; search `function place(anchor` |
| PRINT-01 | Browser print card selector | L2031–2043; search `function openPrint()` |
| UTIL-01 | Calculator number/date and scoped keyboard | L2043–2141; search `function openCalculator()` |
| MOBILE-01 | Dashboard, accordions, nested sections & refresh | L2191–2320; search `const groups={student:` |
| REPORT-01/02 | Document rules and personalized report | L2725–2761; search `const studentRules=` |
| REPORT-03 | Shared screen and PDF blocks | L2764–2813; search `function blocks(r,mode)` |
| PDF-01 | A4 jsPDF layout and export event | L2813–2833; search `function makePdf(mode)` |
| THEME-01 | Device theme chooser and persistent profile-independent setting | L1466–1468; search `const themeSelect=` |
| THEME-02 | Screen-only neutral highlights; central palette tokens | L512-535; search `theme-highlight-tokens` |

## CSS blocks (all in head; original cascade retained)

| Block | Source | Anchor excerpt |
|---|---|---|
| CSS-01 | L8–173 | `:root{--navy:#14243b;--blue:#2457d6;--teal:#0f9d8a;--ink:#1e293b;--muted:#64748b;--line:#e2e8f0;--bg:#f4f7fb;-` |
| CSS-02 | L174–182 | `/* full-width sections */ main,header{max-width:none!important;width:100%} main{margin:0;padding:0 16px 32px} ` |
| CSS-03 | L183–205 | `/* soft, low-glare theme */ :root{--navy:#34433f;--blue:#4f7569;--teal:#5f8f7e;--ink:#3d4743;--muted:#6b746f;-` |
| CSS-04 | L206–214 | `/* compact spacing */ .card{padding:14px!important}.grid{gap:10px} main .card .fields{grid-template-columns:re` |
| CSS-05 | L215–220 | `#section01 .fields.s1{grid-template-columns:repeat(12,minmax(0,1fr))} #section01 h2{margin-bottom:10px} #secti` |
| CSS-06 | L221–221 | `[hidden]{display:none!important}#section01 [data-view=tuition] span.small{margin-left:6px}` |
| CSS-07 | L222–246 | `/* ivory, deep navy, soft gold */ :root{--navy:#1f2f4a;--blue:#2c4268;--teal:#9a7b3f;--ink:#2f3542;--muted:#6f` |
| CSS-08 | L247–253 | `@font-face{font-family:"Public Sans";font-weight:400;font-display:swap;src:url(data:font/woff2;base64,d09GMgAB` |
| CSS-09 | L254–261 | `.sponsor-panel .account-row{grid-template-columns:minmax(0,1.3fr) minmax(0,1.2fr) minmax(0,1.3fr) minmax(0,1.2` |
| CSS-10 | L262–264 | `.warnbox:empty,.blockmsg{display:none}.warnbox{margin:10px 0;padding:10px 12px;border:1px solid #d9a441;border` |
| CSS-11 | L265–265 | `.merge-fields{margin:10px 0;grid-template-columns:repeat(auto-fit,minmax(180px,1fr))!important}#parentTwoField` |
| CSS-12 | L266–275 | `#section05 .fields{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:8px 12px!important} #section05 ` |
| CSS-13 | L276–276 | `#arrivalTable{margin-top:18px;overflow-x:auto}#arrivalTable th,#arrivalTable td{padding:9px 12px!important}#ar` |
| CSS-14 | L277–291 | `#overviewSummary h3{font-size:15px;margin:16px 0 6px} #overviewSummary .overview-table{overflow-x:auto} #overv` |
| CSS-15 | L292–292 | `#sectionWork .fields{grid-template-columns:repeat(4,minmax(0,1fr))}#sectionWork tr.tot td{font-weight:700;back` |
| CSS-16 | L293–297 | `body:not(.view-settings) [data-k="cfgbox"],body:not(.view-settings) #settingsImport{display:none!important} bo` |
| CSS-17 | L298–331 | `#pickDialog{border:1px solid #c9b98f;border-radius:14px;padding:18px;width:min(420px,92vw);max-height:85vh;ove` |
| CSS-18 | L332–414 | `#mHome,#mTop,#mDrawer{display:none} @media screen and (max-width:760px){ body{padding:0 0 env(safe-area-inset-` |
| CSS-19 | L415–466 | `.investor-products{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin:15px 0} .investor-products` |
| CSS-20 | L467–511 | Graphite & Copper approved third palette; screen-only; exact palette #303841/#52606D/#EBD9CE/#F8F5F2/#B77952. |
| CSS-21 | L512-535 | `#theme-highlight-tokens` — neutral totals, subtotals, verdicts, report KPI, dividers, read-only inputs and calculator tabs. Screen only. |
| CSS-22 | L536–570 | `#assessment-ux-styles` — micro-animation, contextual help, notification styles; print/reduced-motion guards |

## Updated contracts and boundaries

- UX release: no financial calculation or serialized field changes. The existing direct label/input relationship is preserved for BDT amount-in-words hints. Runtime help is read-only; private counselor notes not added. CSS-22 and JS00 plus explicitly scoped profile/save/export adapters implement the new features.
- Storage failures are visible and original unreadable profile data is not overwritten; Save distinguishes local persistence from GitHub snapshot success and partial master failure. Download text says requested rather than asserting OS completion.

- Third palette replacement: CSS-20; third row in CSS-21; dropdown option and setAppTheme. Existing glacier device preference migrates to graphite; no profile schema change. Other palette values are unchanged.
- Line-range endpoints shifted by 24 in the previous HTML5 highlight revision are now synchronized with source; JS08 embedded vendor CSS strings are not standalone document styles.

- THEME-02: change neutral highlights only in `#theme-highlight-tokens`. Tokens `--highlight-surface`, `--highlight-ink`, `--highlight-secondary`, `--highlight-border`, `--highlight-muted`, `--highlight-active` are defined per display theme. Scope includes inline JS04 total backgrounds, arrival and work totals, neutral verdicts, report KPI, dividers, read-only inputs, sponsor panel headings and calculator tabs. Do not alter warning, success or error colors; print/PDF and calculations remain separate.

- Amount method Manual: entered savAmount and fdrAmount determine subtotal of each ACTIVE product; bankLoanAmount is read-only sum. Auto: selected target gap; Savings only or FDR only automatically uses total; Both takes entered savings share capped at auto total, FDR residual. Hidden inactive product inputs disabled but retained for profile switching and migration.
- Access and receipt independently modeled: FDR investorAccess/investorReceived, Savings savAccess/savReceived. Agreement still gates study projection; no repayment agreement or repayment-income scenario. Unknown access can project conditionally but not current available. Term-end lock, 180-day holding, current and qualifying planning date differ. Current and projected distinct. Raw fundingParts array records per-product timing, cost and eligibility.
- New default depositSource=own, depositStatus=plannedOwn, receipt unchecked. Planned deposit is not deducted from target; reserve for projected allocation. Explicit historical paid inputs retain existing behavior.
- Gross income solver maintains tax/family/children/annual gap carry-forward. No investor repayment output keys. Other previously approved business rules unchanged.
- Version 1 profile JSON fields preserved except retired termAgree (ignored when loading). Migration when fdrAmount absent derives old total and Savings split, copies legacy global access/receipt to Savings. Old investor term/disclosure document statuses retired; new declaration key separate. Never share credentials. Actual saved values retain priority over defaults.
- Theme selector data-app-theme (device storage study_permit_display_theme_v1); html[data-app-theme=sage] and html[data-app-theme=graphite], CSS screen-only. Classic Ivory, Sage & Teal, Graphite & Copper. Approved palette #303841/#52606D/#EBD9CE/#F8F5F2/#B77952. Legacy glacier preference migrates to graphite in setAppTheme. No profile field; theme does not color PDF. Classic Ivory fallback. meta[name=theme-color] follows the selection.
- Runtime accordions are sibling buttons data-ac-panel, data-ac-fund (own/sectionBank/totalLiquid), data-ac-close, and mobile mTop/mHome/mDrawer. Main card IDs and raw form nodes unchanged. Mobile print and desktop restore retained. Existing JS03 toolbar/data selectors, JS04 data-view, JS06 calculator and picker, JS09 data-doc-key and data-report-pdf remain.
- PDF modes checklist/guide/both use shared blocks; CSV includes raw product rows, model output and docs. Both rely on same state, no standalone calculator duplicated.
- Legacy hidden sponsorAvailable/unmatured/other/obligations are not canonical active account entries; do not re-enable as a second funding source.

## Exact static DOM ID inventory

208 original application IDs + 3 identified head style/script nodes = 211 unique static IDs; 87 input/select/textarea IDs. Runtime UX dialog/notification IDs are separate. Dynamic markup is covered by JS function and selector inventories. Markup defaults may be superseded by startup/loaded profiles.

| Zone | DOM ID | L | Type / markup default | Responsibility |
|---|---|---:|---|---|
| S01 | `section01` | 660 | div  | Student program card |
| S01 | `studentName` | 664 | input text | Student name |
| S01 | `institution` | 665 | input  | Institution |
| S01 | `program` | 666 | input  | Program |
| S01 | `duration` | 667 | select  | Program duration |
| S01 | `living` | 668 | input number readonly = 23448 | Living cost per year (CAD) |
| S01 | `section03` | 670 | div  | Nested tuition card (not visible Section 03) |
| S01 | `tuitionMode` | 673 | select  | Tuition entry method |
| S01 | `scholarshipMode` | 674 | select  | 1st year scholarship? |
| S01 | `scholarshipWrap` | 675 | div  hidden | Toggle Y1 scholarship input |
| S01 | `scholarship` | 675 | input number | Scholarship amount (CAD) |
| S01 | `annualTuitionWrap` | 676 | div  | Single annual tuition entry wrapper |
| S01 | `annualTuition` | 676 | input number | Annual tuition (CAD) |
| S01 | `tuitionMultiplyNote` | 676 | div  | Years × annual tuition explanatory output |
| S01 | `tuitionBDTBreakdown` | 676 | div  | Gross/net tuition BDT display |
| S01 | `customTuitionFields` | 677 | div  hidden | Custom yearly tuition wrapper |
| S01 | `tuition1` | 678 | input number | Year 1 tuition (CAD) |
| S01 | `tuition2` | 679 | input number | Year 2 tuition (CAD) |
| S01 | `tuition3` | 680 | input number | Year 3 tuition (CAD) |
| S01 | `year4TuitionWrap` | 681 | div  | Fourth-year input visibility |
| S01 | `tuition4` | 681 | input number | Year 4 tuition (CAD) |
| S01 | `customTuitionBDTBreakdown` | 683 | div  hidden | Custom tuition conversion display |
| S01 | `tuitionTotalCAD` | 684 | strong  | Total tuition · full program (CAD) |
| S01 | `tuitionTotalBDT` | 685 | strong  | Total tuition · full program (BDT) |
| S02 | `sectionTarget` | 689 | div  | Funding plan/target card |
| S02 | `fundingMethod` | 691 | select  | Funding method |
| S02 | `studyLevel` | 691 | select  | Study level |
| S02 | `classStart` | 691 | input date | Exact class start |
| S02 | `methodDescription` | 691 | p  | Method formula and caveats |
| S02 | `targetTuitionLabel` | 692 | span  | Method-specific tuition label |
| S02 | `sponsorTargetTuitionCAD` | 692 | strong  | Tuition · 2 years |
| S02 | `targetLivingLabel` | 692 | span  | Method-specific living label |
| S02 | `sponsorTargetLivingCAD` | 692 | strong  | Living · 2 years |
| S02 | `sponsorTargetDepositCAD` | 692 | strong  | Less: actually paid tuition deposit only |
| S02 | `sponsorTargetTotalCAD` | 692 | strong  | Required liquid funds target now |
| S02 | `sponsorTargetTotalBDT` | 692 | strong  | Required liquid funds target now (BDT) |
| S02 | `sponsorTargetPlannedDepositCAD` | 692 | strong  | Planned unpaid deposit (included in target) |
| S02-TIME | `intakeBox` | 694 | div  | Intake and milestone sub-card |
| S02-TIME | `intake` | 696 | select  | Intake (ক্লাস শুরু) |
| S02-TIME | `intakeSummary` | 697 | div  | Intake deadline summary |
| S02-TIME | `intakeRows` | 697 | div  | Generated timeline task rows |
| S02-TIME | `uniDone` | 698 | input date hidden | Persisted university application milestone |
| S02-TIME | `prepDone` | 698 | input date hidden | Persisted preparation milestone |
| S02-TIME | `visaDone` | 698 | input date hidden | Persisted visa application milestone |
| S03A | `section02` | 701 | div  | Sponsor own accounts card |
| S03A | `sponsorCount` | 703 | select  | Sponsor 1 2 |
| S03A | `parent1` | 705 | select  | Sponsor 1 relationship |
| S03A | `parentName1` | 705 | input  | Sponsor 1 name (English) |
| S03A | `parentTwoFields` | 705 | div  | Second sponsor conditional visibility |
| S03A | `parent2` | 705 | select  | Sponsor 2 relationship |
| S03A | `parentName2` | 705 | input  | Sponsor 2 name (English) |
| S03A | `savingsTarget` | 705 | input number = 2300000 | Savings target (BDT) |
| S03A | `sponsorAccountPanels` | 706 | div  | Generated sponsor account editing panels |
| S03A | `savingsGapBDT` | 709 | strong  | Listed savings target shortfall |
| S03A | `savingsShare` | 710 | strong  | Savings share of sponsor’s own listed funds |
| S03B | `sectionBank` | 711 | div  | Investor support card |
| S03B | `investorStructure` | 713 | select  | Investor money goes into |
| S03B | `loanMode` | 714 | select  | Amount method |
| S03B | `bankLoanAmount` | 715 | input number readonly = 0 | Derived total investor BDT, read-only |
| S03B | `investorSplitHelp` | 715 | p  | Auto/manual split instruction |
| S03B | `investorProductPanels` | 716 | div  | Responsive product panel wrapper |
| S03B | `savingsSupportPanel` | 717 | section  hidden | Savings-only panel; hidden/disabled when FDR only |
| S03B | `savAmountWrap` | 719 | div  | Savings amount conditional wrapper |
| S03B | `savAmount` | 719 | input number | Explicit Savings amount; manual and auto Both allocation |
| S03B | `savMonthsWrap` | 720 | div  | Savings term conditional wrapper |
| S03B | `savMonths` | 720 | select  | Savings tenure * |
| S03B | `invSavStartWrap` | 721 | div  | Savings start date conditional wrapper |
| S03B | `invSavStart` | 721 | input date | Savings support start date * |
| S03B | `savAccess` | 722 | select  | Independent Savings intake access |
| S03B | `savAccessHelp` | 722 | p  | Dynamic selected Savings access option guidance |
| S03B | `savReceived` | 723 | input checkbox | Independent Savings actual receipt / access confirmation |
| S03B | `savTermsConfirmed` | 724 | input checkbox | Savings written bank terms checked |
| S03B | `savResult` | 725 | div  | Savings margin/duty and eligibility details |
| S03B | `savTiming` | 725 | div  | Generated Savings dates, elapsed/remain and availability |
| S03B | `fdrSupportPanel` | 727 | section  | FDR-only panel; hidden/disabled when Savings only |
| S03B | `fdrAmount` | 729 | input number | Explicit FDR amount; auto residual or manual |
| S03B | `invFdrStartWrap` | 730 | div  | FDR start date conditional wrapper |
| S03B | `invFdrStart` | 730 | input date | FDR support start date * |
| S03B | `fdrMonths` | 731 | input number | FDR duration (months) * |
| S03B | `fdrMarginPct` | 732 | input number = 10 | FDR margin (%) |
| S03B | `fdrChargePct` | 733 | input number = 2 | FDR service charge (% of FDR part) |
| S03B | `fdrProfitPct` | 734 | input number = 8.5 | Expected FDR profit (% yearly) |
| S03B | `fdrProfitBasis` | 735 | select  | FDR profit basis (confirm bank terms) |
| S03B | `fdrTaxPct` | 736 | input number = 10 | Tax on FDR profit (%) |
| S03B | `investorAccess` | 737 | select  | Independent FDR intake access |
| S03B | `fdrAccessHelp` | 737 | p  | Dynamic selected FDR access option guidance |
| S03B | `investorReceived` | 738 | input checkbox | Independent FDR actual receipt / access |
| S03B | `fdrTermsConfirmed` | 739 | input checkbox | FDR margin, charges, profit and tax terms verified |
| S03B | `fdrMargin` | 740 | strong  | FDR margin deposit |
| S03B | `fdrCharges` | 740 | strong  | FDR service charge |
| S03B | `fdrNetDeposit` | 740 | strong  | Net amount in FDR |
| S03B | `fdrProfit` | 740 | strong  | Expected FDR profit after tax |
| S03B | `fdrReturn` | 740 | strong  | Expected amount at maturity (কম-বেশি হতে পারে, কতদিন টাকা রাখছেন তার উপর) |
| S03B | `fdrNetCost` | 740 | strong  | Net FDR cost or benefit |
| S03B | `fdrTiming` | 741 | div  | Generated FDR dates, elapsed/remain and availability |
| S03B | `agreement` | 743 | input checkbox | Funding agreement covering selected products; no repayment agreement gate |
| S03B | `bankPrincipalDisplay` | 745 | strong  | Investor funding amount |
| S03B | `savChargeSummary` | 746 | div  | Savings cost row only when Savings selected |
| S03B | `savChargeLine` | 746 | strong  | Savings margin + excise duty |
| S03B | `bankChargeTotal` | 747 | strong  | Total bank charge (FDR + Savings) |
| S03B | `investorUpfront` | 748 | strong  | FDR margin + Savings interest and duty; not principal |
| S03B | `fdrRefundSummary` | 749 | div  | FDR refundable deposit summary only when FDR selected |
| S03B | `investorRefundable` | 749 | strong  | Estimated FDR net deposit refundable subject to terms |
| S03B | `investorStatus` | 750 | strong  | Status |
| S03C | `totalLiquid` | 753 | div  | Liquid funds card |
| S03C | `liquidRows` | 755 | tbody  | Generated current/projected/eligible source rows |
| S03C | `liquidNote` | 756 | p  | Funding explanation/warnings |
| S03C | `ownFundsDisplay` | 757 | strong  | Projected sponsor funds for required target |
| S03C | `supportDisplay` | 758 | strong  | Eligible investor support for required target |
| S03C | `fundingGapDisplay` | 759 | strong  | Projected shortfall against current required target |
| S03C | `currentFundsDisplay` | 760 | strong  | Current reported funds after actual adjustments |
| S03C | `currentMaturedDisplay` | 761 | strong  | Current six-month funds after actual adjustments |
| S03C | `currentGapDisplay` | 762 | strong  | Current gap against selected funding target (including unpaid deposit) |
| S03C | `currentMaturedGapDisplay` | 763 | strong  | Current gap using only six-month funds |
| S03A | `sponsorAvailable` | 765 | input hidden hidden = 0 | Legacy derived total listed sponsor BDT; not canonical account input |
| S03A | `unmatured` | 765 | input hidden hidden = 0 | Legacy derived pending funds in CAD (pending BDT / FX); not canonical account input |
| S03A | `other` | 765 | input hidden hidden = 0 | Legacy hidden field; updateAccountSummary sets it to 0; not an active funding input |
| S03A | `obligations` | 765 | input hidden hidden = 0 | Legacy hidden field, persisted but not an active calculation input |
| S04 | `section05` | 768 | div  | Arrival and FX card |
| S04 | `fx` | 772 | input number = 86.9910 | Exchange rate · BDT per CAD |
| S04 | `fxOrigin` | 772 | input hidden hidden = fallback | FX provenance: fallback/live/manual |
| S04 | `fxRateDate` | 772 | input hidden hidden | Rate observation date |
| S04 | `fxProvider` | 772 | input hidden hidden | Rate provider metadata |
| S04 | `fxEffective` | 772 | div  | Effective FX source/value display |
| S04 | `fxUpdateStatus` | 772 | div  | Async update status |
| S04 | `applicationFee` | 773 | input number | Application fee (CAD) |
| S04 | `applicationFeeBDT` | 773 | div  | Application fee converted to BDT |
| S04 | `depositSource` | 774 | select  | Deposit কোথা থেকে দেওয়া |
| S04 | `depositStatus` | 775 | select  | New default plannedOwn; preserve explicit historical paid statuses |
| S04 | `tuitionPaid` | 775 | input number | Tuition deposit (CAD) |
| S04 | `tuitionPaidBDT` | 775 | div  | Deposit converted to BDT |
| S04 | `arrivalReserveBDT` | 776 | input number = 0 | Other unpaid arrival / bank costs reserved from sponsor balance (BDT) |
| S04 | `arrivalBudgetConfirmed` | 776 | input checkbox | Other arrival costs separately funded or reserved above |
| S04 | `feeAssumptionsConfirmed` | 776 | input checkbox | Fees and arrival-cost estimates verified |
| S04 | `refusalFee` | 776 | input number = 500 | Refusal-এ কর্তন (CAD) |
| S04 | `permitFee` | 777 | input number = 150 | Visa fee (CAD) |
| S04 | `permitFeeBDT` | 777 | div  | Permit fee converted to BDT |
| S04 | `biometrics` | 778 | input number = 85 | Biometrics fee (CAD) |
| S04 | `biometricsBDT` | 778 | div  | Biometrics converted to BDT |
| S04 | `vfsBDT` | 779 | input number = 6500 | VFS fee (BDT) |
| S04 | `medicalBDT` | 780 | input number readonly = 9500 | Medical fee (BDT) |
| S04 | `documentationBDT` | 780 | input number | Documentation cost (BDT) |
| S04 | `airfareBDT` | 781 | input number readonly = 100000 | One-way plane fare (BDT) |
| S04 | `applicationFeeBDTTotal` | 784 | div  | University application fee |
| S04 | `applicationFeeCADTotal` | 784 | div  | University application fee |
| S04 | `tuitionDepositBDT` | 785 | div  | Tuition deposit before visa |
| S04 | `tuitionDepositCAD` | 785 | div  | Tuition deposit before visa |
| S04 | `departureTotalBDT` | 786 | div  | Total cost until Canada arrival |
| S04 | `departureTotalLakh` | 786 | div  | Total cost until Canada arrival |
| S04 | `medicalSummary` | 788 | strong  | Medical examination fee |
| S04 | `visaFeeSummary` | 788 | strong  | Visa application fee |
| S04 | `biometricsSummary` | 789 | strong  | Biometrics fee |
| S04 | `vfsSummary` | 790 | strong  | VFS fee |
| S04 | `documentationSummary` | 791 | strong  | Documentation cost |
| S04 | `airfareTotal` | 792 | strong  | One-way plane fare |
| S04 | `chargeLine` | 793 | strong  | Bank service charge from FDR margin (not refundable) |
| S04 | `netDepLine` | 793 | strong  | FDR deposit after service charge (refundable) |
| S04 | `departureTotalSummary` | 793 | strong  | All listed expenses before / up to arrival |
| S04 | `fdrReturnArrival` | 793 | strong  | FDR থেকে মেয়াদ শেষে ফেরত (কম-বেশি হতে পারে, কতদিন টাকা রাখছেন তার উপর) |
| S04 | `nonRefund` | 794 | strong  | Outlay excluding net FDR margin (refund depends on terms) |
| S04 | `arrivalTable` | 795 | div  | Generated arrival cost/refund presentation |
| S05 | `section08` | 798 | div  | Allocation card |
| S05 | `allocationContext` | 800 | p  | Method-specific allocation explanation |
| S05 | `allocationRows` | 803 | tbody  | Generated year-by-year allocation rows |
| S06 | `section10` | 807 | div  | Remaining costs card |
| S06 | `remainingTuition` | 810 | div  | Remaining tuition |
| S06 | `remainingLiving` | 811 | div  | Remaining living costs |
| S06 | `shortfall` | 812 | div  | Total funding shortfall |
| S06 | `otherFunds` | 813 | div  | Investor funding applied |
| S07 | `section04` | 817 | div  | Annual income card |
| S07 | `gender` | 817 | select  | Sponsor gender |
| S07 | `age` | 817 | input number = 45 | Sponsor age |
| S07 | `gender2` | 817 | select  | Sponsor 2 gender |
| S07 | `age2` | 817 | input number = 45 | Sponsor 2 age |
| S07 | `familyPeriod` | 817 | select  | Family expenditure is entered |
| S07 | `splitByChildren` | 817 | select  | Divide surplus among children |
| S07 | `childrenCount` | 817 | input number = 1 | Children including student |
| S07 | `taxOverride` | 817 | input number | Annual household tax override (BDT, blank = estimate) |
| S07 | `familyExpenseAnnual` | 817 | input number | Family expenditure (BDT) |
| S07 | `incomeSponsor` | 817 | select  | Sponsor |
| S07 | `incomePick` | 817 | select  | Income category picker (generated choices) |
| S07 | `incomeAdd` | 817 | button button | Add income row control |
| S07 | `incomeList` | 817 | div  | Generated sponsor income entries |
| S07 | `taxAssumptionsConfirmed` | 817 | input checkbox | Sponsor age, gender, tax and rental assumptions verified for this estimate |
| S07 | `incomeContext` | 817 | div  | Funding need from allocation |
| S07 | `incomeVerdict` | 817 | div  | Income assessment and warnings |
| S07 | `incomeSummary` | 817 | div  | Income required vs actual summary |
| S07 | `incomeRows` | 817 | tbody  | Year-by-year income/carry-forward table |
| S08 | `section07` | 818 | div  | Overview card |
| S08 | `overviewSummary` | 820 | div  | Generated consolidated financial overview |
| S08 | `readiness` | 821 | span  hidden | Readiness/warning status |
| S09 | `sectionWork` | 824 | div  | Student work card |
| S09 | `wkProv` | 829 | select  | প্রদেশ |
| S09 | `wkWage` | 830 | input number = 16.40 | ঘণ্টায় মজুরি (CAD) |
| S09 | `wkCD` | 831 | input number = 3 | ক্লাস: দিনে ঘণ্টা |
| S09 | `wkCM` | 832 | input number = 7 | ক্লাস: কত মাস |
| S09 | `wkHD` | 833 | input number = 8 | হলিডে: দিনে ঘণ্টা |
| S09 | `wkHM` | 834 | input number = 5 | হলিডে: কত মাস |
| S09 | `wkWarn` | 836 | p  | Student work estimate warnings |
| S09 | `wkA` | 837 | tbody  | Class/holiday/full-year income table body |
| S10 | `sectionReport` | 840 | div  | Document and financial report card |
| S10 | `reportExportButtons` | 840 | div  | Three mode-specific PDF buttons |
| S10 | `reportExportStatus` | 840 | p  | PDF generation/download status |
| S10 | `studentReport` | 840 | div  | Generated checklist + financial instruction screen |
| EXPORT | `reportActions` | 840 | div  | Original print/CSV/reset actions |
| EXPORT | `csvBtn` | 842 | button  | CSV export button |
| EXPORT | `resetBtn` | 843 | button  | Reset profile/assessment fields button |
| EXPORT | `saveStatus` | 844 | p  | Save operation status |
| UX/STYLE | `assessment-ux-script` | 571 | script | Screen-only display/interaction infrastructure |
| UX/STYLE | `assessment-ux-styles` | 536 | style | Screen-only display/interaction infrastructure |
| UX/STYLE | `theme-highlight-tokens` | 512 | style | Screen-only display/interaction infrastructure |

## First-party JavaScript definition index — original 293 functions/callbacks plus UX supplement

For patched one-line callbacks, line anchors are exact but old column offsets may differ. Read the current anchor instead of relying on historical columns. Same short names can exist in several scopes; use block + lexical path + line:column. Routine anonymous expressions grouped under owner. Call/DOM hints are literal and not a resolved transitive graph.

| Block | Function/path | Location | Role | Calls and DOM hints |
|---|---|---|---|---|
| JS01 | `$` | L851–851:11 | Find element by exact DOM ID | document.getElementById |
| JS01 | `num` | L852–852:13 | Parse numeric field with safe fallback | $, Math.max, Number |
| JS01 | `validFx` | L856–856:15 | Validate exchange rate | Number, Number.isFinite |
| JS01 | `fxRate` | L857–857:14 | Resolve effective BDT/CAD rate | $, Number, validFx, $:fx |
| JS01 | `fxText` | L858–858:14 | Display rate text | Number, String, fxRate, n.toFixed |
| JS01 | `fxMeta` | L860–860:1 | Read FX provenance and date | $, $:fxOrigin, $:fxProvider, $:fxRateDate |
| JS01 | `describeFx` | L861–868:1 | Format FX provenance/status | $, Date.now, Date.parse, Number.isFinite, fxRate, fxText, validFx, $:fx, $:fxEffective, $:fxOrigin, $:fxProvider, $:fxRateDate |
| JS01 | `normalizeFx` | L869–874:1 | Normalize invalid or missing FX metadata | $, .includes, FX_FALLBACK.toFixed, Number, describeFx, fxMeta, validFx, $:fx, $:fxOrigin |
| JS01 | `money` | L875–880:15 | Currency formatter | .format, Number, fxRate |
| JS01 | `pct` | L881–881:13 | Percent formatter | .toFixed |
| JS01 | `set` | L882–882:13 | Update DOM text by ID | $ |
| JS01 | `bdtInWords` | L883–895:1 | BDT amount in words | Math.floor, Math.max, Math.round, Number, parts.join, parts.push, value.toLocaleString |
| JS01 | `bdtMoney` | L896–896:18 | BDT formatting | .format, Math.round, bdtInWords |
| JS01 | `updateBDTInputHints` | L897–907:1 | Refresh BDT amount hints | .forEach, .querySelector, .test, bdtInWords, document.createElement, input.closest, input.getAttribute, input.insertAdjacentElement, input.parentElement.querySelector, root.querySelectorAll |
| JS01 | `estimateTax` | L908–912:1 | Progressive estimated annual tax | Math.max, Math.min |
| JS01 | `event:document.addEventListener:input` | L915–915:35 | Registered input event handler; inspect corresponding event index | e.target.closest, e.target.matches, updateBDTInputHints |
| JS01 | `toDate` | L920–920:24 | Parse UTC date |  |
| JS01 | `todayUTC` | L920–920:61 | UTC current date | Date.UTC, n.getDate, n.getFullYear, n.getMonth |
| JS01 | `addMonths` | L921–921:1 | Calendar month shift | .getUTCDate, Date.UTC, Math.min, d.getUTCDate, d.getUTCFullYear, d.getUTCMonth, x.getUTCFullYear, x.getUTCMonth, x.setUTCDate |
| JS01 | `heldDuration` | L922–922:1 | Human-readable account holding duration | Math.floor, Math.max, Math.round |
| JS01 | `uid` | L925–925:11 | Stable account ID generation | .slice, .toString, Date.now, Math.random, globalThis.crypto.randomUUID |
| JS01 | `selectionDate` | L926–926:21 | Map intake selection to class date | $, .test, Number.isFinite, toDate, $:classStart, $:intake |
| JS01 | `dateISO` | L927–927:15 | Serialize date YYYY-MM-DD | .slice, d.toISOString |
| JS01 | `fundingDates` | L928–928:20 | Derive visa/prep/latest opening planning dates | selectionDate |
| JS01 | `maturityDate` | L929–929:20 | Derive 180-day maturity date | Number.isFinite, toDate |
| JS01 | `parentRules` | L930–930:1 | Enforce sponsor relationship/gender rules | $, sponsorCount, $:gender, $:gender2, $:parent1, $:parent2, $:parentTwoFields |
| JS01 | `ensureAccountIds` | L931–931:1 | Ensure stable persistent account IDs | s.accounts.forEach, seen.add, seen.has, sponsorData.forEach, uid |
| JS01 | `projectedDate` | L932–932:1 | Resolve assessment projection date | fundingDates, todayUTC |
| JS01 | `asOfDate` | L933–933:1 | Current date anchor | todayUTC |
| JS01 | `daysLeft` | L934–934:1 | Days remaining until date | Math.max, Math.round, ageDays, maturityDate, todayUTC |
| JS01 | `started` | L935–935:1 | Check support/account start date | toDate |
| JS01 | `studyDate` | L936–936:1 | Class start date resolution | selectionDate, todayUTC |
| JS01 | `supportPlan` | L937–940:1 | Split principal into FDR/savings plans | $, .filter, Math.min, num, $:fdrTermsConfirmed, $:invFdrStart, $:invSavStart, $:investorAccess, $:investorReceived, $:investorStructure, $:savAccess, $:savReceived |
| JS01 | `supportEnd` | L941–941:1 | Calculate contractual term end | Math.trunc, Number.isInteger, addMonths, toDate |
| JS01 | `supportEligible` | L942–942:1 | Check agreement/date/access eligibility | $, supportEnd, toDate, $:agreement |
| JS01 | `supportCurrent` | L943–943:1 | Check received/withdrawable current eligibility | supportEligible, todayUTC |
| JS01 | `dateText` | L944–944:1 | Date formatter | d.toLocaleDateString |
| JS01 | `syncAges` | L946–946:1 | Refresh computed account ages | .forEach, Math.max, Math.round, s.accounts.forEach, toDate, todayUTC |
| JS01 | `renderIntake` | L947–958:1 | Render intake timeline/milestones | $, .concat, .filter, .flatMap, .sort, activeSponsors, add, addMonths, dateText, document.createElement, $:intakeRows, $:intakeSummary |
| JS01 | `renderIntake.fmt` | L951–951:12 | Formatting helper (scope-specific) | dateText |
| JS01 | `renderIntake.add` | L953–953:30 | Create/duplicate profile or add report doc depending scope | document.createElement, fmt, rows.append |
| JS01 | `event:document.addEventListener:change` | L959–959:36 | Registered change event handler; inspect corresponding event index | $, .slice, .toISOString, calculate, document.getElementById, f.dispatchEvent, n.getTimezoneOffset, renderIntake, $:classStart, $:intake |
| JS01 | `collectAssessment` | L960–971:1 | Serialize fields + structured assessment data | $, .forEach, .map, .toISOString, JSON.parse, JSON.stringify, Number, String, document.querySelectorAll, el.closest, $:fx, document.querySelectorAll:[data-income-source], document.querySelectorAll:input[id],select[id],textarea[id] |
| JS01 | `cleanSponsors` | L972–976:1 | Normalize/migrate sponsor and account arrays | .includes, .map, .test, Array.isArray, Math.max, Number, a.map, accountTypes.includes, n, uid |
| JS01 | `cleanSponsors.n` | L973–973:10 | Normalize sponsor account value | Math.max, Number |
| JS01 | `applyAssessment` | L977–1008:1 | Restore/migrate state and recalculate | $, .forEach, .map, Array.isArray, FX_FALLBACK.toFixed, JSON.parse, JSON.stringify, Math.max, Math.min, Number, $:agreement, $:airfareBDT, $:arrivalBudgetConfirmed, $:classStart, $:familyPeriod, $:fdrAmount, $:fdrTermsConfirmed, $:feeAssumptionsConfirmed |
| JS01 | `saveAssessmentLocal` | L1009–1012:1 | Legacy no-op/stub (real persistence JS03) |  |
| JS01 | `restoreAssessmentLocal` | L1013–1015:1 | Legacy no-op/stub (real persistence JS03) |  |
| JS01 | `maturityLabel` | L1018–1018:1 | Format maturity information | Math.round, ageDays, asOfDate, daysLeft, left.toLocaleString, started, toDate |
| JS01 | `ageDays` | L1019–1019:1 | Convert entered legacy duration to days | Math.max, Number |
| JS01 | `sponsorCount` | L1020–1020:1 | Read active sponsor count | document.getElementById, document.getElementById:sponsorCount |
| JS01 | `activeSponsors` | L1021–1021:1 | Resolve active sponsor records | sponsorCount, sponsorData.slice |
| JS01 | `renderSponsorPanels` | L1022–1032:1 | Render account forms and bind edit/add/remove actions | $, .filter, .forEach, .includes, .join, .querySelector, Number, Object.keys, String, accountTypes.map, $:sponsorAccountPanels |
| JS01 | `renderSponsorPanels.event:b.addEventListener:click` | L1028–1028:84 | Registered click event handler; inspect corresponding event index | Number, calculate, renderSponsorPanels, sponsorData..accounts.push |
| JS01 | `renderSponsorPanels.event:b.addEventListener:click` | L1029–1029:87 | Registered click event handler; inspect corresponding event index | Number, calculate, renderSponsorPanels, sponsorData.si.accounts.push, sponsorData.si.accounts.splice |
| JS01 | `renderSponsorPanels.event:el.addEventListener:input` | L1030–1030:80 | Registered input event handler; inspect corresponding event index | .filter, .forEach, .includes, .querySelector, Number, Object.keys, String, calculate, el.closest, k.includes |
| JS01 | `accountTotals` | L1033–1033:1 | Aggregate balances and maturity categories | $, .forEach, .toLocaleString, Math.max, Math.round, Number, activeSponsors, bdtMoney, daysLeft, fxRate |
| JS01 | `accountTotals.setv` | L1033–1033:486 | Set related DOM summary value | $, .toLocaleString, Math.round, bdtMoney, fxRate, id.replace |
| JS01 | `updateAccountSummary` | L1034–1034:1 | Render per-sponsor summary | $, .toFixed, Math.max, accountTotals, bdtMoney, fxRate, num, setv, $:other, $:savingsShare, $:sponsorAvailable, $:unmatured, num:savingsTarget |
| JS01 | `updateAccountSummary.setv` | L1034–1034:163 | Set related DOM summary value | $, bdtMoney |
| JS01 | `newIncome` | L1039–1039:17 | Create income item |  |
| JS01 | `incomeAnnual` | L1040–1040:1 | Annualize item and rental tenants | .reduce, Array.from, Math.floor, Math.max, Math.min, Number, v |
| JS01 | `incomeAnnual.v` | L1040–1040:34 | Read/normalize value within surrounding scope | Math.max, Number |
| JS01 | `oldIncome` | L1041–1041:1 | Normalize/migrate legacy income | .filter, .map, Object.keys, String, list, newIncome, q.filter, q.reduce, t.every, t.map |
| JS01 | `renderTenants` | L1042–1043:1 | Render rental tenant details | .join, Array.from, Math.floor, Math.max, Math.min, Number, card.querySelector, updateBDTInputHints |
| JS01 | `renderIncomeList` | L1044–1052:1 | Render dynamic income items | $, .filter, .join, Number, Object.keys, document.createElement, free.map, incomeItems.forEach, incomeItems.some, opt, $:incomeAdd, $:incomeList, $:incomePick, $:incomeSponsor |
| JS01 | `renderIncomeList.opt` | L1044–1044:82 | Generate income select options |  |
| JS01 | `renderIncomeList.val` | L1044–1044:155 | Read field value | Number |
| JS01 | `incomeEdit` | L1053–1054:1 | Update dynamic income item | .fill, Array, Math.min, Number, calculate, el.closest, renderTenants |
| JS01 | `incomeChanged` | L1056–1056:21 | Repaint/recalculate after income change | $, .dispatchEvent, calculate, renderIncomeList, $:incomeList |
| JS01 | `event:.addEventListener:change` | L1057–1057:46 | Registered change event handler; inspect corresponding event index | renderIncomeList |
| JS01 | `event:.addEventListener:click` | L1058–1058:41 | Registered click event handler; inspect corresponding event index | $, incomeChanged, incomeItems.push, newIncome, $:incomePick, $:incomeSponsor |
| JS01 | `event:.addEventListener:click` | L1059–1059:42 | Registered click event handler; inspect corresponding event index | b.closest, e.target.closest, incomeChanged, incomeItems.splice |
| JS01 | `renderIncomeSources` | L1060–1060:1 | Legacy empty renderer |  |
| JS01 | `list` | L1061–1061:12 | Parse/normalize legacy list | .map, .split, Math.max, Number, String, x.trim |
| JS01 | `workResult` | L1062–1075:1 | Compute student work estimates and validity | $, .value.trim, Number, Number.isFinite, keys.map, part, raw.every, raw.map |
| JS01 | `workResult.part` | L1068–1072:2 | Compute work class/holiday segment |  |
| JS01 | `drawWork` | L1078–1099:1 | Render work table and warnings | $, .join, .toLocaleString, Math.round, body.replaceChildren, cad, f, fmt, fxRate, mean, $:wkA, $:wkWarn |
| JS01 | `drawWork.cad` | L1086–1086:12 | CAD formatter (scope-specific) | v.toLocaleString |
| JS01 | `drawWork.tk` | L1086–1086:77 | BDT formatter in surrounding calculation | .toLocaleString, Math.round |
| JS01 | `drawWork.fmt` | L1086–1086:126 | Formatting helper (scope-specific) | v.toLocaleString |
| JS01 | `drawWork.mean` | L1088–1088:13 | Compute work period mean |  |
| JS01 | `drawWork.row` | L1089–1089:12 | Construct row in surrounding function | f |
| JS01 | `calculate` | L1101–1327:1 | Main assessment engine; see CALC-01 through CALC-13 | $, .concat, .every, .fill, .filter, .flatMap, .forEach, .includes, .join, .map, $:agreement, $:allocationRows, $:annualTuition, $:arrivalBudgetConfirmed, $:arrivalTable, $:bankLoanAmount, $:childrenCount, $:currentMaturedDisplay |
| JS01 | `calculate.sum` | L1109–1109:12 | Aggregate values in surrounding function | a.reduce |
| JS01 | `calculate.tk` | L1151–1151:11 | BDT formatter in surrounding calculation | .toLocaleString, Math.round |
| JS01 | `calculate.valid` | L1156–1156:34 | Validate value in FDR calculation |  |
| JS01 | `calculate.dateLabel` | L1170–1170:18 | Scoped handler/helper; inspect owner | dateText, toDate |
| JS01 | `calculate.cell` | L1182–1182:14 | Build liquid table cell | .split, money |
| JS01 | `calculate.badge` | L1183–1183:15 | Build funding status badge |  |
| JS01 | `calculate.allocate` | L1204–1204:17 | Allocate own then investor to cost bucket | Math.min |
| JS01 | `calculate.taxOf` | L1218–1218:14 | Sponsor-specific estimated tax | Math.min, estimateTax |
| JS01 | `calculate.B0` | L1220–1220:11 | BDT formatted display | bdtMoney |
| JS01 | `calculate.signed` | L1220–1220:33 | Format positive/negative balances | B0, Math.abs |
| JS01 | `calculate.at` | L1224–1224:39 | Model net income at hypothetical gross | .map, Object.entries, Object.fromEntries, per.map, sum, taxOf |
| JS01 | `calculate.solve` | L1224–1224:234 | Bisection search for gross income required | Math.ceil, at |
| JS01 | `calculate.line` | L1227–1227:13 | Build income output line | B0 |
| JS01 | `calculate.incomeMetric` | L1229–1229:21 | Build income comparison metric | signed |
| JS01 | `calculate.tk` | L1243–1243:11 | BDT formatter in surrounding calculation | .toLocaleString, Math.round |
| JS01 | `calculate.w` | L1243–1243:58 | Amount words helper | bdtInWords |
| JS01 | `calculate.cad` | L1243–1243:109 | CAD formatter (scope-specific) | .toLocaleString, Math.round |
| JS01 | `calculate.row` | L1244–1244:12 | Construct row in surrounding function | cad, tk |
| JS01 | `calculate.cat` | L1245–1245:12 | Arrival cost category |  |
| JS01 | `calculate.sum` | L1246–1246:12 | Aggregate values in surrounding function | tk, w |
| JS01 | `calculate.inCad` | L1247–1247:14 | Convert BDT cost to CAD | num |
| JS01 | `calculate.total` | L1250–1250:14 | Sum arrival table values | a.reduce |
| JS01 | `calculate.amountRow` | L1258–1258:18 | Build overview amount row | .split, B0, money |
| JS01 | `calculate.moneyTable` | L1259–1259:19 | Build overview monetary table |  |
| JS01 | `calculate.overviewIncomeRow` | L1260–1260:26 | Build overview income row | B0 |
| JS01 | `event:.addEventListener:change` | L1328–1328:45 | Registered change event handler; inspect corresponding event index | calculate, renderIncomeList, renderSponsorPanels |
| JS01 | `event:a.addEventListener:click` | L1331–1331:80 | Registered click event handler; inspect corresponding event index | .forEach, a.classList.add, document.querySelectorAll, x.classList.remove, document.querySelectorAll:.side-nav a |
| JS01 | `event:.addEventListener:input` | L1333–1333:39 | Registered input event handler; inspect corresponding event index | $, calculate, $:classStart, $:intake |
| JS01 | `event:.addEventListener:input` | L1333–1333:164 | Registered input event handler; inspect corresponding event index | $, calculate, $:parent1, $:parent2 |
| JS01 | `event:.addEventListener:change` | L1334–1334:39 | Registered change event handler; inspect corresponding event index | $, calculate, workWages..toFixed, $:wkProv, $:wkWage |
| JS01 | `event:.addEventListener:change` | L1335–1335:41 | Registered change event handler; inspect corresponding event index | calculate, syncTuitionMode |
| JS01 | `event:.addEventListener:change` | L1336–1336:44 | Registered change event handler; inspect corresponding event index | calculate, syncTuitionMode |
| JS01 | `syncTuitionMode` | L1337–1342:1 | Synchronize input mode and visible year fields | $, $:annualTuitionWrap, $:customTuitionFields, $:duration, $:tuitionMode, $:year4TuitionWrap |
| JS01 | `event:.addEventListener:click` | L1343–1350:38 | Registered click event handler; inspect corresponding event index | .forEach, .join, .map, .replaceAll, Object.entries, String, URL.createObjectURL, a.click, activeSponsors, collectAssessment, document.querySelectorAll:#incomeRows tr,#allocationRows tr |
| JS02 | `IIFE.recent` | L1367–1367:16 | Validate provider rate date freshness | Date.now, Date.parse, Number.isFinite |
| JS02 | `IIFE.getJSON` | L1368–1372:3 | Fetch provider with timeout | c.abort, clearTimeout, fetch, r.json, setTimeout |
| JS02 | `IIFE.getJSON.timer:setTimeout` | L1369–1369:48 | Scheduled callback; inspect enclosing lifecycle | c.abort |
| JS02 | `IIFE.frankfurter` | L1373–1378:3 | Resolve Frankfurter rate | .concat, .find, getJSON, recent |
| JS02 | `IIFE.event:input.addEventListener:input` | L1390–1393:34 | Registered input event handler; inspect corresponding event index | describeFx, fxMeta, validFx |
| JS02 | `IIFE.event:input.addEventListener:blur` | L1394–1396:33 | Registered blur event handler; inspect corresponding event index | calculate, normalizeFx, validFx |
| JS02 | `IIFE.update` | L1397–1415:3 | Update live/fallback FX with revision guard | String, calculate, document.getElementById, fxMeta, fxRate, fxText, input.dispatchEvent, load, normalizeFx, r.rate.toFixed, document.getElementById:fxOrigin |
| JS03 | `IIFE.read` | L1428–1428:1 | Read persisted JSON safely | JSON.parse, localStorage.getItem |
| JS03 | `IIFE.write` | L1429–1429:13 | Write local storage | JSON.stringify, localStorage.setItem |
| JS03 | `IIFE.copy` | L1430–1430:12 | Deep clone JSON state | JSON.parse, JSON.stringify |
| JS03 | `IIFE.real` | L1435–1435:12 | Normalize profile store | .filter, Object.entries |
| JS03 | `IIFE.cur` | L1436–1436:11 | Current profile accessor |  |
| JS03 | `IIFE.setAppTheme` | L1467–1467:1 | Device theme | .includes, .setAttribute, document.querySelector, localStorage.setItem, document.querySelector:meta[name=theme-color] |
| JS03 | `IIFE.event:themeSelect.addEventListener:change` | L1468–1468:180 | Scoped handler/helper; inspect owner | setAppTheme |
| JS03 | `IIFE.event:.addEventListener:click` | L1469–1472:59 | Registered click event handler; inspect corresponding event index | confirmModal, loadNewest, say |
| JS03 | `IIFE.event:.addEventListener:click` | L1473–1492:60 | Registered click event handler; inspect corresponding event index | .value.trim, JSON.stringify, bar.querySelector, call, encodeURIComponent, fetch, show, v |
| JS03 | `IIFE.event:.addEventListener:click.v` | L1474–1474:72 | Read/normalize value within surrounding scope | .value.trim, bar.querySelector |
| JS03 | `IIFE.event:.addEventListener:click.show` | L1476–1476:14 | Update associated status/UI (scope-specific) |  |
| JS03 | `IIFE.event:.addEventListener:click.call` | L1479–1479:14 | Connection test API request | JSON.stringify, fetch |
| JS03 | `IIFE.q` | L1493–1493:9 | Profile toolbar element query | bar.querySelector |
| JS03 | `IIFE.say` | L1494–1494:1 | Toolbar message | q, q:msg |
| JS03 | `IIFE.persist` | L1495–1495:1 | Save local profile/draft state | write |
| JS03 | `IIFE.blank` | L1497–1509:1 | Create blank assessment (default/migration review) | .forEach, .includes, Object.assign, Object.keys, collectAssessment, copy, document.getElementById |
| JS03 | `IIFE.idFor` | L1510–1513:1 | Create unique profile ID | .replace, .toLowerCase, name.normalize |
| JS03 | `IIFE.paint` | L1514–1519:1 | Render profile picker | .add, .forEach, Object.entries, cur, document.querySelector, q, document.querySelector:.brand-name, q:pick |
| JS03 | `IIFE.sig` | L1520–1520:11 | State signature | JSON.stringify |
| JS03 | `IIFE.capture` | L1521–1530:1 | Capture form; compare meaningful dirty state | .forEach, .trim, JSON.stringify, collectAssessment, copy, core, cur, paint, persist, sig |
| JS03 | `IIFE.capture.core` | L1525–1525:14 | Canonical dirty-check fields | .forEach, JSON.stringify, copy, sp.accounts.forEach |
| JS03 | `IIFE.show` | L1531–1534:1 | Update associated status/UI (scope-specific) | applyAssessment, capture, collectAssessment, copy, cur, paint, persist |
| JS03 | `IIFE.optionModal` | L1536–1550:1 | Select-option dialog | .remove, d.close, d.querySelector, d.showModal, document.body.append, document.createElement, document.createTextNode, document.getElementById, done, l.append, document.getElementById:pickDialog |
| JS03 | `IIFE.optionModal..onclick` | L1547–1547:40 | Scoped dialog/action event callback | d.close |
| JS03 | `IIFE.optionModal..onclick` | L1548–1548:40 | Scoped dialog/action event callback | d.close, done, list.querySelector |
| JS03 | `IIFE.confirmModal` | L1551–1558:1 | Confirmation dialog | .remove, d.close, d.querySelector, d.showModal, document.body.append, document.createElement, document.getElementById, done, document.getElementById:pickDialog |
| JS03 | `IIFE.confirmModal..onclick` | L1556–1556:40 | Scoped dialog/action event callback | d.close |
| JS03 | `IIFE.confirmModal..onclick` | L1556–1556:91 | Scoped dialog/action event callback | d.close, done |
| JS03 | `IIFE.download` | L1559–1564:1 | JSON Blob download | .padStart, JSON.stringify, String, URL.createObjectURL, URL.revokeObjectURL, a.click, a.remove, document.body.appendChild, document.createElement, name.replace |
| JS03 | `IIFE.download.timer:setTimeout` | L1563–1563:106 | Scheduled callback; inspect enclosing lifecycle | URL.revokeObjectURL |
| JS03 | `IIFE.enc` | L1565–1565:11 | UTF-8 base64 encode | .encode, .join, Array.from, String.fromCharCode, btoa |
| JS03 | `IIFE.dec` | L1566–1566:11 | UTF-8 base64 decode | .decode, Uint8Array.from, atob, c.charCodeAt, s.replace |
| JS03 | `IIFE.api` | L1568–1576:1 | GitHub Contents API wrapper | Date.now, JSON.stringify, encodeURIComponent, fetch, r.json |
| JS03 | `IIFE.stamp` | L1577–1580:13 | Snapshot timestamp | .padStart, String, d.getDate, d.getFullYear, d.getHours, d.getMinutes, d.getMonth, d.getSeconds |
| JS03 | `IIFE.masterData` | L1581–1583:1 | Build master JSON from current or saved profiles | .map, .toISOString, real |
| JS03 | `IIFE.putUnique` | L1585–1592:1 | Write unique remote snapshot | .padStart, Array.isArray, JSON.stringify, String, api, enc, list.map, names.includes, stamp |
| JS03 | `IIFE.putMaster` | L1593–1600:1 | Write master snapshot | .padStart, Array.isArray, JSON.stringify, String, api, enc, list.map, masterData, names.includes, stamp |
| JS03 | `IIFE.ensureProfile` | L1601–1608:1 | Ensure current profile exists | .trim, capture, cur, idFor, paint, persist |
| JS03 | `IIFE.saveSelected` | L1609–1617:1 | Persist selected profile locally/remotely | capture, copy, paint, persist, putMaster, putUnique, sig |
| JS03 | `IIFE.ready` | L1618–1618:1 | Remote config readiness |  |
| JS03 | `IIFE.loadNewest` | L1620–1685:1 | Restore newest valid snapshots, fallback and merge | Array.isArray, JSON.parse, Object.entries, Object.keys, api, applyAssessment, c.file.name.match, candidates.forEach, candidates.push, collectAssessment, q:retry |
| JS03 | `IIFE.add` | L1688–1695:6 | Create/duplicate student profile | .catch, .trim, .value.trim, applyAssessment, blank, capture, copy, cur, idFor, persist, q:dup, q:name |
| JS03 | `IIFE.export` | L1696–1703:9 | Export current/master profile JSON | .map, capture, download, masterData, optionModal, real |
| JS03 | `IIFE.impSingle` | L1704–1704:12 | Open single JSON file picker | pickStudentImport |
| JS03 | `IIFE.impMaster` | L1705–1705:12 | Open master JSON file picker | .click, q, q:masterFile |
| JS03 | `IIFE.del` | L1706–1706:6 | Start deletion selection | openDelete |
| JS03 | `IIFE.cfg` | L1707–1707:6 | Toggle settings/config view | q, q:cfgbox |
| JS03 | `IIFE.retry` | L1708–1708:8 | Retry pending remote operation | loadNewest, q, q:retry |
| JS03 | `IIFE.savecfg` | L1709–1713:10 | Save GitHub settings | .forEach, bar.querySelector, bar.querySelectorAll, el.value.trim, localStorage.removeItem, q, say, write, q:cfgbox |
| JS03 | `IIFE.pickStudentImport` | L1715–1726:1 | Choose student import options | .click, .map, blank, idFor, name.trim, optionModal, options.push, prompt, q, real, q:singleFile |
| JS03 | `IIFE.event:.addEventListener:change` | L1728–1738:43 | Registered change event handler; inspect corresponding event index | .trim, JSON.parse, capture, confirm, file.text, say, show |
| JS03 | `IIFE.event:.addEventListener:change` | L1739–1758:43 | Registered change event handler; inspect corresponding event index | .join, Array.isArray, JSON.parse, capture, confirmModal, copy, file.text, list.map, m.students.filter, paint |
| JS03 | `IIFE.openDelete` | L1760–1807:1 | Select profile/file deletions | .map, .remove, Object.keys, blank, boxes.filter, boxes.forEach, capture, d.close, d.querySelector, d.showModal, document.getElementById:pickDialog |
| JS03 | `IIFE.openDelete.sync` | L1778–1784:14 | Sync selected items/checkbox state | boxes.filter |
| JS03 | `IIFE.openDelete.all.onchange` | L1785–1785:16 | Scoped dialog/action event callback | boxes.forEach, sync |
| JS03 | `IIFE.openDelete..onclick` | L1787–1787:40 | Scoped dialog/action event callback | d.close |
| JS03 | `IIFE.openDelete..onclick` | L1788–1805:40 | Scoped dialog/action event callback | .map, Object.keys, blank, boxes.filter, d.close, deleteStudentFiles, persist, putMaster, real, say |
| JS03 | `IIFE.deleteEntry` | L1808–1814:1 | Delete selected remote entry | Array.isArray, api |
| JS03 | `IIFE.deleteStudentFiles` | L1815–1819:1 | Delete student snapshot files | Array.isArray, api |
| JS03 | `IIFE.event:bar.addEventListener:click` | L1821–1821:30 | Registered click event handler; inspect corresponding event index | acts., e.target.closest |
| JS03 | `IIFE.event:.addEventListener:change` | L1824–1824:37 | Registered change event handler; inspect corresponding event index | show |
| JS03 | `IIFE.timer:setInterval` | L1830–1830:13 | Scheduled callback; inspect enclosing lifecycle | capture |
| JS03 | `IIFE.event:addEventListener:beforeunload` | L1831–1834:33 | Registered beforeunload event handler; inspect corresponding event index | .some, Object.values, capture, e.preventDefault |
| JS03 | `IIFE.event:r.addEventListener:click` | L1837–1840:89 | Registered click event handler; inspect corresponding event index | applyAssessment, blank, capture, confirm, cur, say |
| JS03 | `IIFE.event:floatingCalc.addEventListener:click` | L1852–1852:39 | Registered click event handler; inspect corresponding event index | openCalculator |
| JS03 | `IIFE.queued` | L1854–1854:14 | Pending-save state | .then, queue.catch, saveSelected |
| JS03 | `IIFE.note` | L1855–1855:12 | Display autosave status | floating.querySelector |
| JS03 | `IIFE.edited` | L1858–1858:14 | Debounced profile edit capture | Date.now, pending.add |
| JS03 | `IIFE.event:form.addEventListener:click` | L1861–1861:31 | Registered click event handler; inspect corresponding event index | e.target.closest, edited |
| JS03 | `IIFE.timer:setInterval` | L1862–1871:13 | Scheduled callback; inspect enclosing lifecycle | .filter, Date.now, capture, ensureProfile, note, pending.add, pending.clear, pending.delete, queued, ready |
| JS03 | `IIFE.event:.addEventListener:click` | L1872–1882:59 | Registered click event handler; inspect corresponding event index | .map, capture, ensureProfile, floating.querySelector, note, optionModal, queued, real, show |
| JS04 | `IIFE.esc` | L1890–1890:11 | Escape HTML text | .replace, String |
| JS04 | `IIFE.rate` | L1891–1891:12 | Read effective FX for display | fxRate |
| JS04 | `IIFE.cadF` | L1892–1892:12 | Display CAD value | .format |
| JS04 | `IIFE.bdtF` | L1893–1893:12 | Display BDT value | .format |
| JS04 | `IIFE.num` | L1894–1894:11 | Parse numeric field with safe fallback | Number, s.replace |
| JS04 | `IIFE.split` | L1895–1904:1 | Parse formatted money text into cells | bdtF, cadF, num, rate, t.match, text.trim |
| JS04 | `IIFE.cells` | L1905–1907:13 | Build table cells | .slice, .trim, Number, esc, p.1.replace, short, split |
| JS04 | `IIFE.table` | L1908–1908:13 | Create generated table (display or reports by scope) |  |
| JS04 | `IIFE.place` | L1909–1913:1 | Insert generated view beside original | anchor.before, anchor.parentElement.querySelector, document.createElement |
| JS04 | `IIFE.lines` | L1914–1921:1 | Convert summaries into display rows | .join, .map, .replace, cells, esc, getLabel, getValue, items.filter, seen.add, seen.has |
| JS04 | `IIFE.short` | L1922–1928:13 | Short currency hint | .forEach, Math.abs, Math.floor, Math.round, parts.join, parts.push |
| JS04 | `IIFE.inputHint` | L1929–1935:1 | Attach amount hint | Number, bdtF, cadF, document.createElement, document.getElementById, el.after, el.parentElement.querySelector, rate, short |
| JS04 | `IIFE.IIFE.wrap` | L1938–1938:14 | Wrap text within width (scope-specific) | document.getElementById |
| JS04 | `IIFE.render` | L1947–1994:1 | Refresh display adapter generated views | .cloneNode, .forEach, .join, .map, Math.round, Number, T.gross.slice, a.reduce, bdtF, body.closest, document.getElementById:allocationRows, document.getElementById:living, document.getElementById:tuitionMultiplyNote, document.getElementById:tuitionTotalCAD |
| JS04 | `IIFE.render.value` | L1961–1961:17 | Read original financial output for display | .cloneNode, el.querySelector, v.querySelector, v.textContent.trim, w.remove, w.textContent.trim, words.replace |
| JS04 | `IIFE.render.sum` | L1980–1980:92 | Aggregate values in surrounding function | a.reduce |
| JS04 | `IIFE.render.words` | L1988–1988:17 | Currency words helper | Math.round, rate, short |
| JS04 | `IIFE.timer:setTimeout` | L1996–1996:72 | Scheduled callback; inspect enclosing lifecycle | render |
| JS04 | `IIFE.watch` | L1997–1997:13 | Observe source DOM mutations | obs.observe |
| JS04 | `IIFE.event:main.addEventListener:input` | L1998–1998:31 | Registered input event handler; inspect corresponding event index | setTimeout |
| JS05 | `IIFE.route` | L2006–2011:1 | Toggle desktop settings route | .forEach, a.classList.toggle, document.body.classList.toggle, document.getElementById, document.querySelectorAll, location.hash.slice, scrollTo, t.scrollIntoView, document.querySelectorAll:.side-nav a |
| JS06 | `pickModal` | L2017–2030:1 | Multi-select original cards for print | .map, .remove, boxes.filter, boxes.forEach, d.close, d.querySelector, d.showModal, document.body.append, document.createElement, document.createTextNode, document.getElementById:pickDialog |
| JS06 | `pickModal.sync` | L2025–2025:14 | Sync selected items/checkbox state | boxes.filter |
| JS06 | `pickModal.all.onchange` | L2026–2026:16 | Scoped dialog/action event callback | boxes.forEach, sync |
| JS06 | `pickModal..onclick` | L2027–2027:40 | Scoped dialog/action event callback | d.close |
| JS06 | `pickModal.ok.onclick` | L2028–2028:14 | Scoped dialog/action event callback | .map, boxes.filter, d.close, done |
| JS06 | `openPrint` | L2031–2040:1 | Prepare selected cards then invoke browser print | .append, .textContent.trim, .value.trim, String, c.classList.toggle, c.querySelector, cards.forEach, cards.map, document.createElement, document.getElementById, document.getElementById:printName, document.getElementById:studentName, document.querySelector:.brand-name, document.querySelector:header, document.querySelectorAll:main section&gt;.card |
| JS06 | `event:addEventListener:afterprint` | L2041–2041:31 | Registered afterprint event handler; inspect corresponding event index | .forEach, c.classList.remove, document.querySelectorAll, document.querySelectorAll:.print-skip |
| JS06 | `openCalculator` | L2043–2139:1 | Open isolated calculator/date tools | .classList.add, .click, .find, .forEach, .remove, .slice, .test, Date.UTC, Math.abs, Math.floor, document.getElementById:calculatorDialog |
| JS06 | `openCalculator.setExpression` | L2079–2081:23 | Update calculator expression |  |
| JS06 | `openCalculator.tab.onclick` | L2083–2086:17 | Scoped dialog/action event callback | .forEach, d.querySelectorAll, x.classList.toggle |
| JS06 | `openCalculator..onclick` | L2089–2089:43 | Scoped dialog/action event callback | d.close |
| JS06 | `openCalculator.button.onclick` | L2092–2107:20 | Scoped dialog/action event callback | .test, Number, Number.isFinite, Number.isInteger, String, evaluateExpression, expression.value.slice, setExpression, value.toFixed |
| JS06 | `openCalculator.event:d.addEventListener:keydown` | L2110–2116:32 | Scoped handler/helper; inspect owner | .click, .find, .test, d.querySelector, d.querySelectorAll, e.preventDefault, e.stopPropagation |
| JS06 | `openCalculator.iso` | L2119–2119:13 | Format date calculator date | .slice, d.toISOString |
| JS06 | `openCalculator..onclick` | L2122–2137:46 | Scoped dialog/action event callback | Math.abs, Math.floor, Math.max, Math.min, Math.round, addMonths, d.querySelector, end.getUTCFullYear, end.getUTCMonth, start.getUTCFullYear |
| JS06 | `evaluateExpression` | L2141–2185:1 | Recursive arithmetic parser entrypoint | .replace, .test, Number, String, parseExpression, parseFactor, parseNumber, parseTerm, peek, text.slice |
| JS06 | `evaluateExpression.peek` | L2144–2144:14 | Inspect next token |  |
| JS06 | `evaluateExpression.parseNumber` | L2145–2153:21 | Parse numeric token | .test, Number, peek, text.slice |
| JS06 | `evaluateExpression.parseFactor` | L2154–2160:21 | Parse unary/parenthesized factor | .test, parseExpression, parseFactor, parseNumber, peek |
| JS06 | `evaluateExpression.parseTerm` | L2161–2171:19 | Handle multiplication/division | parseFactor, peek |
| JS06 | `evaluateExpression.parseExpression` | L2172–2180:25 | Handle addition/subtraction | parseTerm, peek |
| JS07 | `IIFE.icon` | L2207–2207:12 | Generate mobile icon markup |  |
| JS07 | `IIFE.cardOf` | L2216–2216:14 | Resolve existing card | .closest, document.getElementById |
| JS07 | `IIFE.hashPage` | L2217–2217:16 | Resolve mobile route from hash | .find, Object.keys, groups.k.includes, location.hash.slice |
| JS07 | `IIFE.firstPanel` | L2222–2222:18 | Mobile accordion routing and visibility |  |
| JS07 | `IIFE.fromHash` | L2224–2228:1 | Mobile accordion routing and visibility | cardOf, firstPanel, hashPage, location.hash.slice, panelIds.includes |
| JS07 | `IIFE.closeMenu` | L2248–2248:1 | Close mobile drawer | drawer.close |
| JS07 | `IIFE.openMenu` | L2249–2249:1 | Open mobile drawer | document.body.classList.add, drawer.showModal, menuButton.setAttribute |
| JS07 | `IIFE.event:drawer.addEventListener:close` | L2250–2250:33 | Registered close event handler; inspect corresponding event index | document.body.classList.remove, menuButton.focus, menuButton.setAttribute |
| JS07 | `IIFE.event:drawer.addEventListener:click` | L2251–2251:33 | Registered click event handler; inspect corresponding event index | b.classList.contains, closeMenu, drawer.getBoundingClientRect, e.target.closest, go |
| JS07 | `IIFE.event:bar.addEventListener:click` | L2252–2252:30 | Registered click event handler; inspect corresponding event index | .click, document.getElementById, document.querySelector, e.target.closest, go, openMenu, document.getElementById:floatingCalc, document.querySelector:#floatingSave button |
| JS07 | `IIFE.apply` | L2253–2268:1 | Apply current mobile page visibility | .classList.toggle, .forEach, String, b.removeAttribute, b.setAttribute, bank.classList.toggle, btn.setAttribute, document.body.classList.toggle, document.getElementById, drawer.querySelectorAll, document.getElementById:githubBar |
| JS07 | `IIFE.focusPanel` | L2269–2269:1 | Mobile accordion routing and visibility | el.scrollIntoView, headings.get, requestAnimationFrame |
| JS07 | `IIFE.go` | L2270–2276:1 | Navigate mobile page/hash | closeMenu, document.body.classList.remove, firstPanel, focusPanel, history.replaceState, refresh, scrollTo |
| JS07 | `IIFE.event:grid.addEventListener:click` | L2277–2281:31 | Mobile accordion routing and visibility | .find, Object.keys, b.scrollIntoView, e.target.closest, focusPanel, groups.k.includes, refresh |
| JS07 | `IIFE.event:addEventListener:hashchange` | L2282–2282:31 | Registered hashchange event handler; inspect corresponding event index | focusPanel, fromHash, refresh |
| JS07 | `IIFE.val` | L2283–2283:11 | Read field value | .trim, document.getElementById |
| JS07 | `IIFE.filled` | L2284–2284:14 | Evaluate mobile card completeness | .some, .test, document.querySelectorAll |
| JS07 | `IIFE.draw` | L2285–2299:1 | Render mobile home/nav cards | .contains, .every, .filter, .find, .join, Object.keys, cardOf, document.getElementById, document.querySelectorAll, filled, document.getElementById:sponsorTargetTotalBDT, document.querySelectorAll:.warnbox |
| JS07 | `IIFE.event:home.addEventListener:click` | L2300–2300:31 | Registered click event handler; inspect corresponding event index | e.target.closest, go |
| JS07 | `IIFE.status` | L2301–2314:1 | Refresh mobile header/save status | .test, .textContent.trim, bar.querySelector, document.querySelector, el.querySelector, label.replace, val, document.querySelector:#floatingSave [data-k=saveMsg], document.querySelector:#githubBar [data-k=pick], val:studentName |
| JS07 | `IIFE.refresh` | L2315–2315:1 | Refresh mobile UI | apply, draw, status |
| JS07 | `IIFE.event:addEventListener:?` | L2316–2316:62 | Registered ? event handler; inspect corresponding event index | setTimeout |
| JS07 | `IIFE.event:mq.addEventListener:change` | L2319–2319:30 | Registered change event handler; inspect corresponding event index | closeMenu, document.body.classList.contains, fromHash, refresh |
| JS09 | `IIFE.$` | L2723–2723:9 | Find element by exact DOM ID | document.getElementById |
| JS09 | `IIFE.fmt` | L2723–2723:45 | Formatting helper (scope-specific) | .toLocaleString, Math.round, Number.isFinite |
| JS09 | `IIFE.cad` | L2723–2723:124 | CAD formatter (scope-specific) | fmt |
| JS09 | `IIFE.bdt` | L2723–2723:145 | BDT formatter | fmt |
| JS09 | `IIFE.both` | L2723–2723:167 | Format both CAD/BDT | bdt, cad |
| JS09 | `IIFE.txt` | L2724–2724:11 | Normalize report text | $, .value.trim |
| JS09 | `IIFE.displayDate` | L2724–2724:53 | Format report date |  |
| JS09 | `IIFE.norm` | L2737–2737:12 | Normalize identity for stable report doc key | .normalize, .toLowerCase, .trim, String |
| JS09 | `IIFE.buildReportData` | L2738–2760:1 | Generate personalized documents and report data | .filter, .forEach, .map, .slice, .toISOString, Object.keys, activeSponsors, add, c.fundDates.some, c.fundingParts.some, txt:institution, txt:intake, txt:program, txt:studentName, txt:studyLevel |
| JS09 | `IIFE.buildReportData.section` | L2742–2742:2 | Create report section (scope-specific) | sections.push |
| JS09 | `IIFE.buildReportData.add` | L2743–2743:2 | Add document to current report section and assign key/status | docs.push, s.docs.push, statusSet.includes |
| JS09 | `IIFE.el` | L2762–2762:10 | Create report element | document.createElement, parent.append |
| JS09 | `IIFE.table` | L2763–2763:13 | Create generated table (display or reports by scope) | el, headers.forEach, r.forEach, rows.forEach |
| JS09 | `IIFE.blocks` | L2764–2796:1 | Build shared screen/PDF content blocks | .join, .test, Math.max, String, b.push, bdt, both, c.fundDates.map, c.fundDates.some, c.fundingParts.map |
| JS09 | `IIFE.blocks.heading` | L2765–2765:30 | Create heading content block | b.push |
| JS09 | `IIFE.blocks.p` | L2765–2765:67 | Create paragraph block | b.push |
| JS09 | `IIFE.blocks.t` | L2765–2765:101 | Create table block | b.push |
| JS09 | `IIFE.blocks.section` | L2767–2767:16 | Create report section (scope-specific) | heading |
| JS09 | `IIFE.screen` | L2797–2810:1 | Render report screen and document controls | $, b.rows.forEach, blocks, buildReportData, cell.replaceChildren, el, root.replaceChildren, select.setAttribute, table, $:studentReport |
| JS09 | `IIFE.event:.addEventListener:change` | L2812–2812:46 | Registered change event handler; inspect corresponding event index | $, .dispatchEvent, .querySelector, buildReportData, $:studentReport |
| JS09 | `IIFE.makePdf` | L2813–2832:1 | Generate PDF from shared report blocks | .map, .replace, .test, Error, Math.max, Math.min, String, b.rows.map, blocks, bs.forEach |
| JS09 | `IIFE.makePdf.font` | L2818–2818:21 | Set jsPDF font/style | doc.setFont, doc.setFontSize, doc.setTextColor |
| JS09 | `IIFE.makePdf.clean` | L2819–2819:14 | Sanitize PDF text | .replace, String |
| JS09 | `IIFE.makePdf.wrap` | L2820–2820:13 | Wrap text within width (scope-specific) | clean, doc.splitTextToSize, font |
| JS09 | `IIFE.makePdf.page` | L2821–2821:13 | Create PDF page | doc.addPage |
| JS09 | `IIFE.makePdf.ensure` | L2822–2822:15 | Ensure vertical space before drawing | page |
| JS09 | `IIFE.makePdf.paragraph` | L2823–2823:2 | Render PDF paragraph | doc.text, ensure, font, wrap |
| JS09 | `IIFE.makePdf.rowInfo` | L2824–2824:2 | Measure PDF table row | Math.max, cells.map, lines.map, wrap |
| JS09 | `IIFE.makePdf.drawRow` | L2825–2825:2 | Draw PDF table row | doc.rect, doc.setDrawColor, doc.setFillColor, doc.setLineWidth, doc.text, font, info.lines.forEach |
| JS09 | `IIFE.makePdf.tableInfo` | L2826–2826:2 | Compute PDF table columns | .map, b.rows.map, rowInfo, rows.reduce |
| JS09 | `IIFE.makePdf.renderTable` | L2827–2827:2 | Render and paginate PDF table | Error, drawRow, ensure, page, tableInfo |
| JS09 | `IIFE.event:.addEventListener:click` | L2835–2835:51 | Registered click event handler; inspect corresponding event index | $, URL.createObjectURL, URL.revokeObjectURL, calculate, doc.output, document.createElement, document.createTextNode, makePdf, save.click, status.append, $:reportExportStatus |

## Registered listeners — original 50 literal registrations plus UX supplement

| Block/scope | Line | Event | Exact excerpt |
|---|---|---|---|
| JS01/ | L915:1 | input | `document.addEventListener('input',e=&gt;{if(e.target.matches('input[type=number]'))updateBDTInputHints(e.target.closest('.account-row,.sponsor-tax-card,.card')\|\|do` |
| JS01/ | L959:1 | change | `document.addEventListener('change',e=&gt;{const id=e.target.dataset&&(e.target.dataset.done\|\|e.target.dataset.date);if(id){const f=document.getElementById(id),n=ne` |
| JS01/renderSponsorPanels | L1028:57 | click | `b.addEventListener('click',()=&gt;{sponsorData[Number(b.dataset.addAccount)].accounts.push({type:'Savings Account',amount:0,age:0,unit:'months'});renderSponsorPane` |
| JS01/renderSponsorPanels | L1029:60 | click | `b.addEventListener('click',()=&gt;{const si=Number(b.dataset.removeAccount),ai=Number(b.dataset.ai);sponsorData[si].accounts.splice(ai,1);if(!sponsorData[si].accou` |
| JS01/renderSponsorPanels | L1030:52 | input | `el.addEventListener('input',()=&gt;{const si=Number(el.dataset.si),ai=Number(el.dataset.ai),a=sponsorData[si].accounts[ai];const newValue=['type','unit','start'].i` |
| JS01/ | L1055:1 | input | `$('incomeList').addEventListener('input',incomeEdit)` |
| JS01/ | L1055:54 | change | `$('incomeList').addEventListener('change',incomeEdit)` |
| JS01/ | L1057:1 | change | `$('incomeSponsor').addEventListener('change',()=&gt;renderIncomeList())` |
| JS01/ | L1058:1 | click | `$('incomeAdd').addEventListener('click',()=&gt;{const k=$('incomePick').value;if(k){incomeItems.push(newIncome(k,+$('incomeSponsor').value));incomeChanged()}})` |
| JS01/ | L1059:1 | click | `$('incomeList').addEventListener('click',e=&gt;{const b=e.target.closest('[data-remove]');if(b){incomeItems.splice(b.closest('[data-i]').dataset.i,1);incomeChanged` |
| JS01/ | L1328:1 | change | `$('sponsorCount').addEventListener('change',()=&gt;{renderSponsorPanels();renderIncomeList();calculate()})` |
| JS01/ | L1331:53 | click | `a.addEventListener('click',()=&gt;{document.querySelectorAll('.side-nav a').forEach(x=&gt;x.classList.remove('active'));a.classList.add('active')})` |
| JS01/ | L1332:55 | input | `el.addEventListener('input',calculate)` |
| JS01/ | L1333:2 | input | `$('intake').addEventListener('input',()=&gt;{$('classStart').value=$('intake').value?$('intake').value+'-01':'';calculate()})` |
| JS01/ | L1333:126 | input | `$('parent2').addEventListener('input',()=&gt;{if($('parent1').value===$('parent2').value)$('parent1').value=$('parent2').value==='Father'?'Mother':'Father';calcula` |
| JS01/ | L1334:1 | change | `$('wkProv').addEventListener('change',()=&gt;{$('wkWage').value=workWages[$('wkProv').value].toFixed(2);calculate()})` |
| JS01/ | L1335:1 | change | `$('duration').addEventListener('change',()=&gt;{syncTuitionMode();calculate()})` |
| JS01/ | L1336:1 | change | `$('tuitionMode').addEventListener('change',()=&gt;{syncTuitionMode();calculate()})` |
| JS01/ | L1343:1 | click | `$('csvBtn').addEventListener('click',()=&gt;{ const d=collectAssessment(),rows=[['Field','Value'],...Object.entries(d.fields).map(([k,v])=&gt;[k,v])]; activeSpons` |
| JS02/IIFE | L1390:3 | input | `input.addEventListener('input',()=&gt;{ if(!auto){fxRevision++;window.__autoRate=undefined;fxMeta(validFx(input.value)?'manual':'fallback');status.textContent` |
| JS02/IIFE | L1394:3 | blur | `input.addEventListener('blur',()=&gt;{ if(!validFx(input.value)){fxRevision++;normalizeFx();status.textContent='Invalid or blank rate restored to explicit old` |
| JS02/IIFE | L1416:3 | click | `btn.addEventListener('click',update)` |
| JS03/IIFE | L1468:142 | change | `themeSelect.addEventListener('change',()=&gt;setAppTheme(themeSelect.value))` |
| JS03/IIFE | L1469:1 | click | `bar.querySelector('[data-load]').addEventListener('click',()=&gt;{ if(!cfg.token){say('Enter your token and press Save settings first.');return} confirmModal` |
| JS03/IIFE | L1473:1 | click | `bar.querySelector('[data-check]').addEventListener('click',async e=&gt;{ const btn=e.currentTarget,out=bar.querySelector('[data-checkout]'),v=k=&gt;bar.querySelect` |
| JS03/IIFE | L1728:1 | change | `q('singleFile').addEventListener('change',async e=&gt;{ const file=e.target.files[0],id=e.target.dataset.target;e.target.value='';capture(); if(!file\|\|!id)re` |
| JS03/IIFE | L1739:1 | change | `q('masterFile').addEventListener('change',async e=&gt;{ const file=e.target.files[0];e.target.value='';if(!file)return; try{ const m=JSON.parse(await fi` |
| JS03/IIFE | L1821:1 | click | `bar.addEventListener('click',e=&gt;{const b=e.target.closest('[data-a]');if(b&&acts[b.dataset.a])acts[b.dataset.a]()})` |
| JS03/IIFE | L1824:1 | change | `q('pick').addEventListener('change',e=&gt;show(e.target.value))` |
| JS03/IIFE | L1831:1 | beforeunload | `addEventListener('beforeunload',e=&gt;{ capture(); if(Object.values(store.profiles).some(p=&gt;p.dirty)){e.preventDefault();e.returnValue=''} })` |
| JS03/IIFE | L1837:62 | click | `r.addEventListener('click',()=&gt;{ if(!confirm('Reset all fields for '+cur().name+'?'))return; applyAssessment(blank(cur().name));capture();say('Reset local` |
| JS03/IIFE | L1852:1 | click | `floatingCalc.addEventListener('click',()=&gt;{if(typeof openCalculator==='function')openCalculator()})` |
| JS03/IIFE | L1860:1 | input | `form.addEventListener('input',edited)` |
| JS03/IIFE | L1860:39 | change | `form.addEventListener('change',edited)` |
| JS03/IIFE | L1861:1 | click | `form.addEventListener('click',e=&gt;{if(e.target.closest('[data-add-account],[data-remove-account],#incomeAdd,[data-remove]'))edited(e)})` |
| JS03/IIFE | L1872:1 | click | `floating.querySelector('button').addEventListener('click',()=&gt;{ capture();ensureProfile(); if(!real().length){note('Student name likhun, tarpor Save chapu` |
| JS04/IIFE | L1998:1 | input | `main.addEventListener('input',()=&gt;setTimeout(render,0))` |
| JS05/IIFE | L2012:1 | hashchange | `addEventListener('hashchange',route)` |
| JS06/ | L2041:1 | afterprint | `addEventListener('afterprint',()=&gt;document.querySelectorAll('.print-skip').forEach(c=&gt;c.classList.remove('print-skip')))` |
| JS06/openCalculator | L2110:3 | keydown | `d.addEventListener('keydown',e=&gt;{ if(e.key==='Escape'\|\|e.ctrlKey\|\|e.metaKey\|\|e.altKey\|\|d.querySelector('[data-panel="number"]').hidden)return; const k` |
| JS07/IIFE | L2250:1 | close | `drawer.addEventListener('close',()=&gt;{document.body.classList.remove('m-menu-open');menuButton.setAttribute('aria-expanded','false');if(mq.matches)menuButton.foc` |
| JS07/IIFE | L2251:1 | click | `drawer.addEventListener('click',e=&gt;{const b=e.target.closest('button');if(b?.dataset.mPage)go(b.dataset.mPage);else if(b?.classList.contains('m-close'))closeMen` |
| JS07/IIFE | L2252:1 | click | `bar.addEventListener('click',e=&gt;{const b=e.target.closest('button');if(!b)return;switch(b.dataset.action){case'menu':openMenu();break;case'save':document.queryS` |
| JS07/IIFE | L2277:1 | click | `grid.addEventListener('click',e=&gt;{ const b=e.target.closest('button'); if(b?.dataset.acPanel){const id=b.dataset.acPanel;activePanel=activePanel===id?null:i` |
| JS07/IIFE | L2282:1 | hashchange | `addEventListener('hashchange',()=&gt;{if(!mq.matches)return;if(!location.hash&&tab==='settings'){tab='home';activePanel=null}else fromHash();refresh();if(activePan` |
| JS07/IIFE | L2300:1 | click | `home.addEventListener('click',e=&gt;{const b=e.target.closest('[data-m-page]');if(b)go(b.dataset.mPage)})` |
| JS07/IIFE | L2319:1 | change | `mq.addEventListener('change',()=&gt;{if(!mq.matches)closeMenu();else if(location.hash)fromHash();else if(tab==='settings'&&!document.body.classList.contains('view-` |
| JS07/IIFE | L2320:1 | load | `addEventListener('load',refresh)` |
| JS09/IIFE | L2812:1 | change | `$('studentReport').addEventListener('change',e=&gt;{const k=e.target.dataset.docKey;if(!k)return;docStatus[k]=e.target.value;const r=buildReportData();const stat=$` |
| JS09/IIFE | L2835:1 | click | `$('reportExportButtons').addEventListener('click',e=&gt;{const mode=e.target.dataset.reportPdf;if(!mode)return;try{calculate();const{doc,file}=makePdf(mode),status` |

## Raw data contract

At CALC-13-PUBLISH: 

```javascript
window.__calculation={method,years,tuition:[...tuition],award,living,fx,rateSource:$('fxOrigin').value,rateDate:$('fxRateDate').value,totalT,totalCost,targetCAD,target,targetGap,ownForTarget,investorForTarget,ownListed:acct.total,own,investor,investorListed:P,plannedGross,receivedGross,currentOwn,currentInvestor,currentGap,deposit,currentDeposit,plannedDeposit,arrivalReserve,arrivalTotal,refusalRefundTotal,fundingParts,short,remT,remL,G,tax,taxEstimate,override,family,householdNet,net,children,split,ready,needYear,required,bad,bal,worst,need:need.map((x,i)=>({...x,year:i+1})),fundDates,classStart:dateISO(dateInfo.start),cutoff:dateISO(dateInfo.cutoff),visa:dateISO(dateInfo.visa),latestOpening:dateISO(dateInfo.last),deadline,warnings:[...warns],programInputReady};
```

Formatted map M plus __R work fields remains CSV source; additionally direct fundingParts product records are exported as separate rows. REPORT-02 consumes raw __calculation and personalized docs. Always test numerical owner, not formatted strings.


## UX-01 exact addition / ownership supplement

| Block | Definition | Line | Function |
|---|---|---:|---|
| JS00/JS03 | `clear` | L575 | Dismiss keyed notice and timer |
| JS00/JS03 | `notify` | L576 | Status/error notification, persistent storage warning |
| JS00/JS03 | `download` | L588 | Blob download request and failure reporting |
| JS00/JS03 | `openHelp` | L621 | Read-only help dialog with focus return |
| JS00/JS03 | `init` | L631 | Decorate labels without moving them; result highlight |
| JS00/JS03 | `storageError` | L1426 | Persistent local storage warning |
| JS00/JS03 | `validStore` | L1427 | Protect unreadable profile store |

New runtime IDs: `uxNotices`, `uxHelpDialog`, `uxHelpTitle`, `uxHelpText`. Buttons use `data-help-for`; alerts use `data-notice` and `data-kind`. DOMContentLoaded installs the help buttons, per-button click opens help, dialog close restores focus, and MutationObserver highlights text changes without changing raw values. Existing direct labels are preserved. `assessmentUI` exposes notify/clear/download to owning JS01 (CSV), JS03 (profile/save/JSON), JS06 (print) and JS09 (PDF).
