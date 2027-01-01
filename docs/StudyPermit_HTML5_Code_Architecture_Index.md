# StudyPermit HTML5 — Code Architecture Index

Source: **index.html** | SHA-256: `252C93C7997A4D62845512197F4C7D115F0AF3E2AA9E164757E43D5903D2D082` | 801,651 bytes | 2,892 physical lines. Date: 1 January 2027.

This supersedes the prior final architecture index for the HTML5/theme revision. Keep with StudyPermit_HTML5_Change_Impact_Index.md. Logical zone labels are documentation only. Exact existing DOM IDs and functions are listed below. Never use old trial line numbers for this file. After editing, verify hash, anchor and intended scope; regenerate the map.

## UI cards and anchors

| Zone | Anchor | Source line |
|---|---|---|
| UI-S01 | `#section01` | L662 |
| UI-S02 | `#sectionTarget` | L691 |
| UI-S02-TIME | `#intakeBox` | L696 |
| UI-S03A | `#section02` | L703 |
| UI-S03B | `#sectionBank` | L713 |
| UI-S03C | `#totalLiquid` | L755 |
| UI-S04 | `#section05` | L770 |
| UI-S05 | `#section08` | L805 |
| UI-S06 | `#section10` | L814 |
| UI-S07 | `#section04` | L826 |
| UI-S08 | `#section07` | L827 |
| UI-S09 | `#sectionWork` | L833 |
| UI-S10 | `#sectionReport` | L849 |
| UI-EXPORT | `#reportActions` | L849 |

## Script boundaries

| Block | Source | Purpose |
|---|---|---|
| JS00 | L571–645 | UX-01 HELP-01 NOTICE-01: screen-only helper; no financial state |
| JS01 | L859–1404 | Core model, state, calculation, CSV |
| JS02 | L1405–1469 | FX async/manual/fallback |
| JS03 | L1470–1934 | Profiles, GitHub, theme device setting |
| JS04 | L1935–2050 | Display adapter |
| JS05 | L2052–2063 | Desktop settings/hash |
| JS06 | L2065–2235 | Browser print and utility calculator |
| JS07 | L2237–2371 | Responsive dashboard/accordion |
| JS08 | L2372–2770 | Embedded jsPDF vendor — do not edit |
| JS09 | L2771–2888 | Personalized docs, shared report blocks, PDF |

## Logical calculation/workflow zones

| Zone | Responsibility | Exact anchor range |
|---|---|---|
| CORE-01 | Numeric, FX and tax helpers | L860–917; search `const $ =` |
| DATE-01 | Investor and sponsor dates/terms/current gating | L929–956; search `const DAY=` |
| STATE-01 | Assessment import/export and migration | L969–1029; search `function collectAssessment(` |
| SPONSOR-01 | Sponsor account identities and totals | L1037–1054; search `const accountTypes=` |
| INCOME-01 | Structured income and annualization | L1058–1082; search `const incomeNames=` |
| WORK-01 | Isolated student job income | L1082–1138; search `function workResult(` |
| CALC-01-TUITION | Yearly tuition/living and scholarship | L1138–1147; search `function calculate(){` |
| CALC-02-DEPOSIT-OWN | Own-only deposit, actual vs planned and cost reserve | L1148–1174; search `const rawDep=` |
| CALC-03-TARGET | Target A/B and cost-adjusted sizing / explicit product split | L1154–1174; search `const method=$(` |
| CALC-04-SAVINGS | Shared Savings interest/duty and FDR upfront cost owner | L1122–1127; search `function ownBankCosts(` |
| CALC-05-FDR | FDR profit, product eligibility and timing | L1194–1217; search `const profit=` |
| CALC-06-LIQUID | Current, projected, matured, target gaps after reserves | L1218–1241; search `const targetGap=Math.max` |
| CALC-07-ALLOCATION | Own tuition first (all years); investor only living; exact need | L1242–1257; search `let o=own/fx` |
| CALC-08-TAX-FAMILY | Sponsor income, estimated tax, family/children | L1258–1262; search `const n2=sponsorCount()` |
| CALC-09-INCOME-NEED | Carry-forward and academic-only gross solver | L1262–1281; search `const B0=n=&gt;` |
| CALC-10-ARRIVAL | Arrival total, own budget, conditional refund | L1281–1297; search `const arrival=` |
| CALC-11-OVERVIEW | Summary of own requirement, proof target and academic costs | L1298–1343; search `const titleYears=` |
| CALC-12-VALIDATION | Warnings / own-fund gap and timeline readiness | L1344–1370; search `if(rawDep>` |
| CALC-13-PUBLISH | Raw model and CSV-facing map | L1371–1372; search `window.__calculation=` |
| FN-OWN-01 | Single bank upfront owner and bounded automatic proof sizing | L1122–1137; search `ownBankCosts`, `sizeInvestorForTarget` |
| CSV-01 | CSV output including separate investor products | L1392–1400; search `$('csvBtn').addEventListener` |
| PROFILE-01 | Profile, GitHub and new device theme | L1474–1570; search `const STORE=` |
| DISPLAY-01 | Generated tables ignoring hidden summary rows | L1958–1996; search `function place(anchor` |
| PRINT-01 | Browser print card selector | L2080–2092; search `function openPrint()` |
| UTIL-01 | Calculator number/date and scoped keyboard | L2092–2190; search `function openCalculator()` |
| MOBILE-01 | Dashboard, accordions, nested sections & refresh | L2240–2369; search `const groups={student:` |
| REPORT-01/02 | Document rules and personalized report | L2774–2810; search `const studentRules=` |
| REPORT-03 | Shared screen and PDF blocks | L2813–2863; search `function blocks(r,mode)` |
| PDF-01 | A4 jsPDF layout and export event | L2863–2883; search `function makePdf(mode)` |
| THEME-01 | Device theme chooser and persistent profile-independent setting | L1515–1517; search `const themeSelect=` |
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

- Historical r1 UX release did not change the financial model. Current r2 changes only the explicitly approved own-funding rule and dependent data/report fields. The existing direct label/input relationship is preserved for BDT amount-in-words hints. Runtime help is read-only; private counselor notes not added. CSS-22 and JS00 plus explicitly scoped profile/save/export adapters implement the new features.
- Storage failures are visible and original unreadable profile data is not overwritten; Save distinguishes local persistence from GitHub snapshot success and partial master failure. Download text says requested rather than asserting OS completion.

- Third palette replacement: CSS-20; third row in CSS-21; dropdown option and setAppTheme. Existing glacier device preference migrates to graphite; no profile schema change. Other palette values are unchanged.
- Line-range endpoints shifted by 24 in the previous HTML5 highlight revision are now synchronized with source; JS08 embedded vendor CSS strings are not standalone document styles.

- THEME-02: change neutral highlights only in `#theme-highlight-tokens`. Tokens `--highlight-surface`, `--highlight-ink`, `--highlight-secondary`, `--highlight-border`, `--highlight-muted`, `--highlight-active` are defined per display theme. Scope includes inline JS04 total backgrounds, arrival and work totals, neutral verdicts, report KPI, dividers, read-only inputs, sponsor panel headings and calculator tabs. Do not alter warning, success or error colors; print/PDF and calculations remain separate.

- Amount method Manual: entered savAmount and fdrAmount determine subtotal of each ACTIVE product; bankLoanAmount is read-only sum. Auto: cost-adjusted target gap (bounded fixed-point estimate using own bank payment); Savings only or FDR only automatically uses total; Both takes entered savings share capped at auto total, FDR residual. Hidden inactive product inputs disabled but retained for profile switching and migration.
- Access and receipt independently modeled: FDR investorAccess/investorReceived, Savings savAccess/savReceived. Agreement still gates study projection; no repayment agreement or repayment-income scenario. Unknown access can project conditionally but not current available. Term-end lock, 180-day holding, current and qualifying planning date differ. Current and projected distinct. Raw fundingParts array records per-product timing, cost and eligibility.
- Deposit source is locked to own; plannedOwn remains default; receipt unchecked. Planned deposit reduces only own projected allocation, not proof target. Paid/paidBefore retain timing semantics. Legacy investor-paid or separate-source profiles require explicit review; hidden ownPolicyLegacy archives old conflicting fields.
- Gross income solver maintains tax/family/children/annual academic gap carry-forward, with new own-first tuition allocation. Upfront own-cost shortfall is separately reported; never add overlapping gap figures. No investor repayment output keys.
- Version 1 profile JSON retains prior fields, plus new paid-other/unlisted cost inputs and legacy review field. Derived reserve is recomputed after import; old manual value never added again. Retired termAgree ignored. Migration when fdrAmount absent derives old total and Savings split, copies legacy global access/receipt to Savings. Old investor term/disclosure document statuses retired; new declaration key separate. Never share credentials. Actual saved values retain priority over defaults.
- Theme selector data-app-theme (device storage study_permit_display_theme_v1); html[data-app-theme=sage] and html[data-app-theme=graphite], CSS screen-only. Classic Ivory, Sage & Teal, Graphite & Copper. Approved palette #303841/#52606D/#EBD9CE/#F8F5F2/#B77952. Legacy glacier preference migrates to graphite in setAppTheme. No profile field; theme does not color PDF. Classic Ivory fallback. meta[name=theme-color] follows the selection.
- Runtime accordions are sibling buttons data-ac-panel, data-ac-fund (own/sectionBank/totalLiquid), data-ac-close, and mobile mTop/mHome/mDrawer. Main card IDs retained; approved own budget fields and result IDs added in existing shared DOM. Mobile print and desktop restore retained. Existing JS03 toolbar/data selectors, JS04 data-view, JS06 calculator and picker, JS09 data-doc-key and data-report-pdf remain.
- PDF modes checklist/guide/both use shared blocks; CSV includes raw product rows, model output and docs. Both rely on same state, no standalone calculator duplicated.
- Legacy hidden sponsorAvailable/unmatured/other/obligations are not canonical active account entries; do not re-enable as a second funding source.

## Exact static DOM ID inventory

217 unique static IDs; 90 input/select/textarea IDs. All 211 r1 IDs retained; 6 approved additions. Runtime UX dialog/notification IDs are separate. Dynamic markup is covered by JS function and selector inventories. Markup defaults may be superseded by startup/loaded profiles.

| Zone | DOM ID | L | Type / markup default | Responsibility |
|---|---|---:|---|---|
| S01 | `section01` | 662 | div  | Student program card |
| S01 | `studentName` | 666 | input text | Student name |
| S01 | `institution` | 667 | input  | Institution |
| S01 | `program` | 668 | input  | Program |
| S01 | `duration` | 669 | select  | Program duration |
| S01 | `living` | 670 | input number readonly = 23448 | Living cost per year (CAD) |
| S01 | `section03` | 672 | div  | Nested tuition card (not visible Section 03) |
| S01 | `tuitionMode` | 675 | select  | Tuition entry method |
| S01 | `scholarshipMode` | 676 | select  | 1st year scholarship? |
| S01 | `scholarshipWrap` | 677 | div  hidden | Toggle Y1 scholarship input |
| S01 | `scholarship` | 677 | input number | Scholarship amount (CAD) |
| S01 | `annualTuitionWrap` | 678 | div  | Single annual tuition entry wrapper |
| S01 | `annualTuition` | 678 | input number | Annual tuition (CAD) |
| S01 | `tuitionMultiplyNote` | 678 | div  | Years × annual tuition explanatory output |
| S01 | `tuitionBDTBreakdown` | 678 | div  | Gross/net tuition BDT display |
| S01 | `customTuitionFields` | 679 | div  hidden | Custom yearly tuition wrapper |
| S01 | `tuition1` | 680 | input number | Year 1 tuition (CAD) |
| S01 | `tuition2` | 681 | input number | Year 2 tuition (CAD) |
| S01 | `tuition3` | 682 | input number | Year 3 tuition (CAD) |
| S01 | `year4TuitionWrap` | 683 | div  | Fourth-year input visibility |
| S01 | `tuition4` | 683 | input number | Year 4 tuition (CAD) |
| S01 | `customTuitionBDTBreakdown` | 685 | div  hidden | Custom tuition conversion display |
| S01 | `tuitionTotalCAD` | 686 | strong  | Total tuition · full program (CAD) |
| S01 | `tuitionTotalBDT` | 687 | strong  | Total tuition · full program (BDT) |
| S02 | `sectionTarget` | 691 | div  | Funding plan/target card |
| S02 | `fundingMethod` | 693 | select  | Funding method |
| S02 | `studyLevel` | 693 | select  | Study level |
| S02 | `classStart` | 693 | input date | Exact class start |
| S02 | `methodDescription` | 693 | p  | Method formula and caveats |
| S02 | `targetTuitionLabel` | 694 | span  | Method-specific tuition label |
| S02 | `sponsorTargetTuitionCAD` | 694 | strong  | Tuition · 2 years |
| S02 | `targetLivingLabel` | 694 | span  | Method-specific living label |
| S02 | `sponsorTargetLivingCAD` | 694 | strong  | Living · 2 years |
| S02 | `sponsorTargetDepositCAD` | 694 | strong  | Less: actually paid tuition deposit only |
| S02 | `sponsorTargetTotalCAD` | 694 | strong  | Required liquid funds target now |
| S02 | `sponsorTargetTotalBDT` | 694 | strong  | Required liquid funds target now (BDT) |
| S02 | `sponsorTargetPlannedDepositCAD` | 694 | strong  | Planned unpaid deposit (included in target) |
| S02-TIME | `intakeBox` | 696 | div  | Intake and milestone sub-card |
| S02-TIME | `intake` | 698 | select  | Intake (ক্লাস শুরু) |
| S02-TIME | `intakeSummary` | 699 | div  | Intake deadline summary |
| S02-TIME | `intakeRows` | 699 | div  | Generated timeline task rows |
| S02-TIME | `uniDone` | 700 | input date hidden | Persisted university application milestone |
| S02-TIME | `prepDone` | 700 | input date hidden | Persisted preparation milestone |
| S02-TIME | `visaDone` | 700 | input date hidden | Persisted visa application milestone |
| S03A | `section02` | 703 | div  | Sponsor own accounts card |
| S03A | `sponsorCount` | 705 | select  | Sponsor 1 2 |
| S03A | `parent1` | 707 | select  | Sponsor 1 relationship |
| S03A | `parentName1` | 707 | input  | Sponsor 1 name (English) |
| S03A | `parentTwoFields` | 707 | div  | Second sponsor conditional visibility |
| S03A | `parent2` | 707 | select  | Sponsor 2 relationship |
| S03A | `parentName2` | 707 | input  | Sponsor 2 name (English) |
| S03A | `savingsTarget` | 707 | input number = 2300000 | Savings target (BDT) |
| S03A | `sponsorAccountPanels` | 708 | div  | Generated sponsor account editing panels |
| S03A | `savingsGapBDT` | 711 | strong  | Listed savings target shortfall |
| S03A | `savingsShare` | 712 | strong  | Savings share of sponsor’s own listed funds |
| S03B | `sectionBank` | 713 | div  | Investor support card |
| S03B | `investorStructure` | 715 | select  | Investor money goes into |
| S03B | `loanMode` | 716 | select  | Amount method |
| S03B | `bankLoanAmount` | 717 | input number readonly = 0 | Derived total investor BDT, read-only |
| S03B | `investorSplitHelp` | 717 | p  | Auto/manual split instruction |
| S03B | `investorProductPanels` | 718 | div  | Responsive product panel wrapper |
| S03B | `savingsSupportPanel` | 719 | section  hidden | Savings-only panel; hidden/disabled when FDR only |
| S03B | `savAmountWrap` | 721 | div  | Savings amount conditional wrapper |
| S03B | `savAmount` | 721 | input number | Explicit Savings amount; manual and auto Both allocation |
| S03B | `savMonthsWrap` | 722 | div  | Savings term conditional wrapper |
| S03B | `savMonths` | 722 | select  | Savings tenure * |
| S03B | `invSavStartWrap` | 723 | div  | Savings start date conditional wrapper |
| S03B | `invSavStart` | 723 | input date | Savings support start date * |
| S03B | `savAccess` | 724 | select  | Independent Savings intake access |
| S03B | `savAccessHelp` | 724 | p  | Dynamic selected Savings access option guidance |
| S03B | `savReceived` | 725 | input checkbox | Independent Savings actual receipt / access confirmation |
| S03B | `savTermsConfirmed` | 726 | input checkbox | Savings written bank terms checked |
| S03B | `savResult` | 727 | div  | Savings margin/duty and eligibility details |
| S03B | `savTiming` | 727 | div  | Generated Savings dates, elapsed/remain and availability |
| S03B | `fdrSupportPanel` | 729 | section  | FDR-only panel; hidden/disabled when Savings only |
| S03B | `fdrAmount` | 731 | input number | Explicit FDR amount; auto residual or manual |
| S03B | `invFdrStartWrap` | 732 | div  | FDR start date conditional wrapper |
| S03B | `invFdrStart` | 732 | input date | FDR support start date * |
| S03B | `fdrMonths` | 733 | input number | FDR duration (months) * |
| S03B | `fdrMarginPct` | 734 | input number = 10 | FDR margin (%) |
| S03B | `fdrChargePct` | 735 | input number = 2 | FDR service charge (% of FDR part) |
| S03B | `fdrProfitPct` | 736 | input number = 8.5 | Expected FDR profit (% yearly) |
| S03B | `fdrProfitBasis` | 737 | select  | FDR profit basis (confirm bank terms) |
| S03B | `fdrTaxPct` | 738 | input number = 10 | Tax on FDR profit (%) |
| S03B | `investorAccess` | 739 | select  | Independent FDR intake access |
| S03B | `fdrAccessHelp` | 739 | p  | Dynamic selected FDR access option guidance |
| S03B | `investorReceived` | 740 | input checkbox | Independent FDR actual receipt / access |
| S03B | `fdrTermsConfirmed` | 741 | input checkbox | FDR margin, charges, profit and tax terms verified |
| S03B | `fdrMargin` | 742 | strong  | FDR margin deposit |
| S03B | `fdrCharges` | 742 | strong  | FDR service charge |
| S03B | `fdrNetDeposit` | 742 | strong  | Net amount in FDR |
| S03B | `fdrProfit` | 742 | strong  | Expected FDR profit after tax |
| S03B | `fdrReturn` | 742 | strong  | Expected amount at maturity (কম-বেশি হতে পারে, কতদিন টাকা রাখছেন তার উপর) |
| S03B | `fdrNetCost` | 742 | strong  | Net FDR cost or benefit |
| S03B | `fdrTiming` | 743 | div  | Generated FDR dates, elapsed/remain and availability |
| S03B | `agreement` | 745 | input checkbox | Funding agreement covering selected products; no repayment agreement gate |
| S03B | `bankPrincipalDisplay` | 747 | strong  | Investor funding amount |
| S03B | `savChargeSummary` | 748 | div  | Savings cost row only when Savings selected |
| S03B | `savChargeLine` | 748 | strong  | Savings margin + excise duty |
| S03B | `bankChargeTotal` | 749 | strong  | Total bank charge (FDR + Savings) |
| S03B | `investorUpfront` | 750 | strong  | FDR margin + Savings interest and duty; not principal |
| S03B | `fdrRefundSummary` | 751 | div  | FDR refundable deposit summary only when FDR selected |
| S03B | `investorRefundable` | 751 | strong  | Estimated FDR net deposit refundable subject to terms |
| S03B | `investorStatus` | 752 | strong  | Status |
| S03C | `totalLiquid` | 755 | div  | Liquid funds card |
| S03C | `liquidRows` | 757 | tbody  | Generated current/projected/eligible source rows |
| S03C | `liquidNote` | 758 | p  | Funding explanation/warnings |
| S03C | `ownFundsDisplay` | 759 | strong  | Projected sponsor funds for required target |
| S03C | `supportDisplay` | 760 | strong  | Eligible investor support for required target |
| S03C | `fundingGapDisplay` | 761 | strong  | Projected shortfall against current required target |
| S03C | `currentFundsDisplay` | 762 | strong  | Current reported funds after actual adjustments |
| S03C | `currentMaturedDisplay` | 763 | strong  | Current six-month funds after actual adjustments |
| S03C | `currentGapDisplay` | 764 | strong  | Current gap against selected funding target (including unpaid deposit) |
| S03C | `currentMaturedGapDisplay` | 765 | strong  | Current gap using only six-month funds |
| S03A | `sponsorAvailable` | 767 | input hidden hidden = 0 | Legacy derived total listed sponsor BDT; not canonical account input |
| S03A | `unmatured` | 767 | input hidden hidden = 0 | Legacy derived pending funds in CAD (pending BDT / FX); not canonical account input |
| S03A | `other` | 767 | input hidden hidden = 0 | Legacy hidden field; updateAccountSummary sets it to 0; not an active funding input |
| S03A | `obligations` | 767 | input hidden hidden = 0 | Legacy hidden field, persisted but not an active calculation input |
| S04 | `section05` | 770 | div  | Arrival and FX card |
| S04 | `fx` | 774 | input number = 86.9910 | Exchange rate · BDT per CAD |
| S04 | `fxOrigin` | 774 | input hidden hidden = fallback | FX provenance: fallback/live/manual |
| S04 | `fxRateDate` | 774 | input hidden hidden | Rate observation date |
| S04 | `fxProvider` | 774 | input hidden hidden | Rate provider metadata |
| S04 | `fxEffective` | 774 | div  | Effective FX source/value display |
| S04 | `fxUpdateStatus` | 774 | div  | Async update status |
| S04 | `applicationFee` | 775 | input number | Application fee (CAD) |
| S04 | `applicationFeeBDT` | 775 | div  | Application fee converted to BDT |
| S04 | `depositSource` | 776 | select disabled | Fixed sponsor own funds; legacy identifier retained |
| S04 | `depositStatus` | 777 | select | Actual paid / balance timing or planned; no separate investor source |
| S04 | `tuitionPaid` | 777 | input number | Tuition deposit (CAD) |
| S04 | `tuitionPaidBDT` | 777 | div  | Deposit converted to BDT |
| S04 | `arrivalReserveBDT` | 780 | input number readonly | Calculated unpaid non-tuition reserve, not manual |
| S04 | `arrivalBudgetConfirmed` | 780 | input checkbox | Own balance and already-paid cost figures reconciled |
| S04 | `feeAssumptionsConfirmed` | 780 | input checkbox | Fees and arrival-cost estimates verified |
| S04 | `refusalFee` | 780 | input number = 500 | Refusal-এ কর্তন (CAD) |
| S04 | `permitFee` | 781 | input number = 150 | Visa fee (CAD) |
| S04 | `permitFeeBDT` | 781 | div  | Permit fee converted to BDT |
| S04 | `biometrics` | 782 | input number = 85 | Biometrics fee (CAD) |
| S04 | `biometricsBDT` | 782 | div  | Biometrics converted to BDT |
| S04 | `vfsBDT` | 783 | input number = 6500 | VFS fee (BDT) |
| S04 | `medicalBDT` | 784 | input number readonly = 9500 | Medical fee (BDT) |
| S04 | `documentationBDT` | 784 | input number | Documentation cost (BDT) |
| S04 | `airfareBDT` | 785 | input number readonly = 100000 | One-way plane fare (BDT) |
| S04 | `applicationFeeBDTTotal` | 788 | div  | University application fee |
| S04 | `applicationFeeCADTotal` | 788 | div  | University application fee |
| S04 | `tuitionDepositBDT` | 789 | div  | Tuition deposit before visa |
| S04 | `tuitionDepositCAD` | 789 | div  | Tuition deposit before visa |
| S04 | `departureTotalBDT` | 790 | div  | Total cost until Canada arrival |
| S04 | `departureTotalLakh` | 790 | div  | Total cost until Canada arrival |
| S04 | `medicalSummary` | 792 | strong  | Medical examination fee |
| S04 | `visaFeeSummary` | 792 | strong  | Visa application fee |
| S04 | `biometricsSummary` | 793 | strong  | Biometrics fee |
| S04 | `vfsSummary` | 794 | strong  | VFS fee |
| S04 | `documentationSummary` | 795 | strong  | Documentation cost |
| S04 | `airfareTotal` | 796 | strong  | One-way plane fare |
| S04 | `chargeLine` | 797 | strong  | Bank service charge from FDR margin (not refundable) |
| S04 | `netDepLine` | 797 | strong  | FDR deposit after service charge (refundable) |
| S04 | `departureTotalSummary` | 797 | strong  | All listed expenses before / up to arrival |
| S04 | `fdrReturnArrival` | 797 | strong  | FDR থেকে মেয়াদ শেষে ফেরত (কম-বেশি হতে পারে, কতদিন টাকা রাখছেন তার উপর) |
| S04 | `nonRefund` | 798 | strong  | Outlay excluding net FDR margin (refund depends on terms) |
| S04 | `arrivalTable` | 799 | div  | Generated arrival cost/refund presentation |
| S05 | `section08` | 805 | div  | Allocation card |
| S05 | `allocationContext` | 807 | p | Same own-tuition-first allocation for both methods |
| S05 | `allocationRows` | 810 | tbody  | Generated year-by-year allocation rows |
| S06 | `section10` | 814 | div  | Remaining costs card |
| S06 | `remainingTuition` | 817 | div  | Remaining tuition |
| S06 | `remainingLiving` | 818 | div  | Remaining living costs |
| S06 | `shortfall` | 819 | div  | Total funding shortfall |
| S06 | `otherFunds` | 820 | div  | Investor funding applied |
| S07 | `section04` | 826 | div  | Annual income card |
| S07 | `gender` | 826 | select  | Sponsor gender |
| S07 | `age` | 826 | input number = 45 | Sponsor age |
| S07 | `gender2` | 826 | select  | Sponsor 2 gender |
| S07 | `age2` | 826 | input number = 45 | Sponsor 2 age |
| S07 | `familyPeriod` | 826 | select  | Family expenditure is entered |
| S07 | `splitByChildren` | 826 | select  | Divide surplus among children |
| S07 | `childrenCount` | 826 | input number = 1 | Children including student |
| S07 | `taxOverride` | 826 | input number | Annual household tax override (BDT, blank = estimate) |
| S07 | `familyExpenseAnnual` | 826 | input number | Family expenditure (BDT) |
| S07 | `incomeSponsor` | 826 | select  | Sponsor |
| S07 | `incomePick` | 826 | select  | Income category picker (generated choices) |
| S07 | `incomeAdd` | 826 | button button | Add income row control |
| S07 | `incomeList` | 826 | div  | Generated sponsor income entries |
| S07 | `taxAssumptionsConfirmed` | 826 | input checkbox | Sponsor age, gender, tax and rental assumptions verified for this estimate |
| S07 | `incomeContext` | 826 | div  | Funding need from allocation |
| S07 | `incomeVerdict` | 826 | div  | Income assessment and warnings |
| S07 | `incomeSummary` | 826 | div  | Income required vs actual summary |
| S07 | `incomeRows` | 826 | tbody  | Year-by-year income/carry-forward table |
| S08 | `section07` | 827 | div  | Overview card |
| S08 | `overviewSummary` | 829 | div  | Generated consolidated financial overview |
| S08 | `readiness` | 830 | span  hidden | Readiness/warning status |
| S09 | `sectionWork` | 833 | div  | Student work card |
| S09 | `wkProv` | 838 | select  | প্রদেশ |
| S09 | `wkWage` | 839 | input number = 16.40 | ঘণ্টায় মজুরি (CAD) |
| S09 | `wkCD` | 840 | input number = 3 | ক্লাস: দিনে ঘণ্টা |
| S09 | `wkCM` | 841 | input number = 7 | ক্লাস: কত মাস |
| S09 | `wkHD` | 842 | input number = 8 | হলিডে: দিনে ঘণ্টা |
| S09 | `wkHM` | 843 | input number = 5 | হলিডে: কত মাস |
| S09 | `wkWarn` | 845 | p  | Student work estimate warnings |
| S09 | `wkA` | 846 | tbody  | Class/holiday/full-year income table body |
| S10 | `sectionReport` | 849 | div  | Document and financial report card |
| S10 | `reportExportButtons` | 849 | div  | Three mode-specific PDF buttons |
| S10 | `reportExportStatus` | 849 | p  | PDF generation/download status |
| S10 | `studentReport` | 849 | div  | Generated checklist + financial instruction screen |
| EXPORT | `reportActions` | 849 | div  | Original print/CSV/reset actions |
| EXPORT | `csvBtn` | 851 | button  | CSV export button |
| EXPORT | `resetBtn` | 852 | button  | Reset profile/assessment fields button |
| EXPORT | `saveStatus` | 853 | p  | Save operation status |
| UX/STYLE | `assessment-ux-script` | 571 | script | Screen-only display/interaction infrastructure |
| UX/STYLE | `assessment-ux-styles` | 536 | style | Screen-only display/interaction infrastructure |
| UX/STYLE | `theme-highlight-tokens` | 512 | style | Screen-only display/interaction infrastructure |
| S04 | `otherExtraCostBDT` | 778 | input number | Additional unlisted cost, never duplicate a listed line item |
| S04 | `arrivalAlreadyPaidBDT` | 779 | input number | Actual non-tuition cost paid from own funds and reflected in listed balance |
| S04 | `ownPolicyLegacy` | 780 | input hidden | Prior incompatible source/status/reserve archived for reconciliation; no active reserve |
| S04 | `ownFundingPlan` | 801 | div | Raw-model own funds budget and actionable upfront/full program gaps |
| S06 | `ownMandatoryGapDisplay` | 821 | div | Additional own funding for all tuition and costs |
| S06 | `totalExtraFundingDisplay` | 822 | div | Remaining own mandatory gap plus uncovered living; do not add to academic gap |

## First-party JavaScript definition index — original 293 functions/callbacks plus UX supplement

For patched one-line callbacks, remapped legacy index coordinates are navigational anchors; changed functions use exact owner spans and new definition anchors below. Column offsets within changed lines are not guaranteed. Read the current anchor instead of relying on historical columns. Same short names can exist in several scopes; use block + lexical path + line:column. Routine anonymous expressions grouped under owner. Call/DOM hints are literal and not a resolved transitive graph.

| Block | Function/path | Location | Role | Calls and DOM hints |
|---|---|---|---|---|
| JS01 | `$` | L860–860:11 | Find element by exact DOM ID | document.getElementById |
| JS01 | `num` | L861–861:13 | Parse numeric field with safe fallback | $, Math.max, Number |
| JS01 | `validFx` | L865–865:15 | Validate exchange rate | Number, Number.isFinite |
| JS01 | `fxRate` | L866–866:14 | Resolve effective BDT/CAD rate | $, Number, validFx, $:fx |
| JS01 | `fxText` | L867–867:14 | Display rate text | Number, String, fxRate, n.toFixed |
| JS01 | `fxMeta` | L869–869:1 | Read FX provenance and date | $, $:fxOrigin, $:fxProvider, $:fxRateDate |
| JS01 | `describeFx` | L870–877:1 | Format FX provenance/status | $, Date.now, Date.parse, Number.isFinite, fxRate, fxText, validFx, $:fx, $:fxEffective, $:fxOrigin, $:fxProvider, $:fxRateDate |
| JS01 | `normalizeFx` | L878–883:1 | Normalize invalid or missing FX metadata | $, .includes, FX_FALLBACK.toFixed, Number, describeFx, fxMeta, validFx, $:fx, $:fxOrigin |
| JS01 | `money` | L884–889:15 | Currency formatter | .format, Number, fxRate |
| JS01 | `pct` | L890–890:13 | Percent formatter | .toFixed |
| JS01 | `set` | L891–891:13 | Update DOM text by ID | $ |
| JS01 | `bdtInWords` | L892–904:1 | BDT amount in words | Math.floor, Math.max, Math.round, Number, parts.join, parts.push, value.toLocaleString |
| JS01 | `bdtMoney` | L905–905:18 | BDT formatting | .format, Math.round, bdtInWords |
| JS01 | `updateBDTInputHints` | L906–916:1 | Refresh BDT amount hints | .forEach, .querySelector, .test, bdtInWords, document.createElement, input.closest, input.getAttribute, input.insertAdjacentElement, input.parentElement.querySelector, root.querySelectorAll |
| JS01 | `estimateTax` | L917–921:1 | Progressive estimated annual tax | Math.max, Math.min |
| JS01 | `event:document.addEventListener:input` | L924–924:35 | Registered input event handler; inspect corresponding event index | e.target.closest, e.target.matches, updateBDTInputHints |
| JS01 | `toDate` | L929–929:24 | Parse UTC date |  |
| JS01 | `todayUTC` | L929–929:61 | UTC current date | Date.UTC, n.getDate, n.getFullYear, n.getMonth |
| JS01 | `addMonths` | L930–930:1 | Calendar month shift | .getUTCDate, Date.UTC, Math.min, d.getUTCDate, d.getUTCFullYear, d.getUTCMonth, x.getUTCFullYear, x.getUTCMonth, x.setUTCDate |
| JS01 | `heldDuration` | L931–931:1 | Human-readable account holding duration | Math.floor, Math.max, Math.round |
| JS01 | `uid` | L934–934:11 | Stable account ID generation | .slice, .toString, Date.now, Math.random, globalThis.crypto.randomUUID |
| JS01 | `selectionDate` | L935–935:21 | Map intake selection to class date | $, .test, Number.isFinite, toDate, $:classStart, $:intake |
| JS01 | `dateISO` | L936–936:15 | Serialize date YYYY-MM-DD | .slice, d.toISOString |
| JS01 | `fundingDates` | L937–937:20 | Derive visa/prep/latest opening planning dates | selectionDate |
| JS01 | `maturityDate` | L938–938:20 | Derive 180-day maturity date | Number.isFinite, toDate |
| JS01 | `parentRules` | L939–939:1 | Enforce sponsor relationship/gender rules | $, sponsorCount, $:gender, $:gender2, $:parent1, $:parent2, $:parentTwoFields |
| JS01 | `ensureAccountIds` | L940–940:1 | Ensure stable persistent account IDs | s.accounts.forEach, seen.add, seen.has, sponsorData.forEach, uid |
| JS01 | `projectedDate` | L941–941:1 | Resolve assessment projection date | fundingDates, todayUTC |
| JS01 | `asOfDate` | L942–942:1 | Current date anchor | todayUTC |
| JS01 | `daysLeft` | L943–943:1 | Days remaining until date | Math.max, Math.round, ageDays, maturityDate, todayUTC |
| JS01 | `started` | L944–944:1 | Check support/account start date | toDate |
| JS01 | `studyDate` | L945–945:1 | Class start date resolution | selectionDate, todayUTC |
| JS01 | `supportPlan` | L946–949:1 | Split principal into FDR/savings plans | $, .filter, Math.min, num, $:fdrTermsConfirmed, $:invFdrStart, $:invSavStart, $:investorAccess, $:investorReceived, $:investorStructure, $:savAccess, $:savReceived |
| JS01 | `supportEnd` | L950–950:1 | Calculate contractual term end | Math.trunc, Number.isInteger, addMonths, toDate |
| JS01 | `supportEligible` | L951–951:1 | Check agreement/date/access eligibility | $, supportEnd, toDate, $:agreement |
| JS01 | `supportCurrent` | L952–952:1 | Check received/withdrawable current eligibility | supportEligible, todayUTC |
| JS01 | `dateText` | L953–953:1 | Date formatter | d.toLocaleDateString |
| JS01 | `syncAges` | L955–955:1 | Refresh computed account ages | .forEach, Math.max, Math.round, s.accounts.forEach, toDate, todayUTC |
| JS01 | `renderIntake` | L956–967:1 | Render intake timeline/milestones | $, .concat, .filter, .flatMap, .sort, activeSponsors, add, addMonths, dateText, document.createElement, $:intakeRows, $:intakeSummary |
| JS01 | `renderIntake.fmt` | L960–960:12 | Formatting helper (scope-specific) | dateText |
| JS01 | `renderIntake.add` | L962–962:30 | Create/duplicate profile or add report doc depending scope | document.createElement, fmt, rows.append |
| JS01 | `event:document.addEventListener:change` | L968–968:36 | Registered change event handler; inspect corresponding event index | $, .slice, .toISOString, calculate, document.getElementById, f.dispatchEvent, n.getTimezoneOffset, renderIntake, $:classStart, $:intake |
| JS01 | `collectAssessment` | L969–980:1 | Serialize fields + structured assessment data | $, .forEach, .map, .toISOString, JSON.parse, JSON.stringify, Number, String, document.querySelectorAll, el.closest, $:fx, document.querySelectorAll:[data-income-source], document.querySelectorAll:input[id],select[id],textarea[id] |
| JS01 | `cleanSponsors` | L981–985:1 | Normalize/migrate sponsor and account arrays | .includes, .map, .test, Array.isArray, Math.max, Number, a.map, accountTypes.includes, n, uid |
| JS01 | `cleanSponsors.n` | L982–982:10 | Normalize sponsor account value | Math.max, Number |
| JS01 | `applyAssessment` | L986–1028:1 | Restore/migrate state and recalculate | $, .forEach, .map, Array.isArray, FX_FALLBACK.toFixed, JSON.parse, JSON.stringify, Math.max, Math.min, Number, $:agreement, $:airfareBDT, $:arrivalBudgetConfirmed, $:classStart, $:familyPeriod, $:fdrAmount, $:fdrTermsConfirmed, $:feeAssumptionsConfirmed |
| JS01 | `saveAssessmentLocal` | L1029–1032:1 | Legacy no-op/stub (real persistence JS03) |  |
| JS01 | `restoreAssessmentLocal` | L1033–1035:1 | Legacy no-op/stub (real persistence JS03) |  |
| JS01 | `maturityLabel` | L1038–1038:1 | Format maturity information | Math.round, ageDays, asOfDate, daysLeft, left.toLocaleString, started, toDate |
| JS01 | `ageDays` | L1039–1039:1 | Convert entered legacy duration to days | Math.max, Number |
| JS01 | `sponsorCount` | L1040–1040:1 | Read active sponsor count | document.getElementById, document.getElementById:sponsorCount |
| JS01 | `activeSponsors` | L1041–1041:1 | Resolve active sponsor records | sponsorCount, sponsorData.slice |
| JS01 | `renderSponsorPanels` | L1042–1052:1 | Render account forms and bind edit/add/remove actions | $, .filter, .forEach, .includes, .join, .querySelector, Number, Object.keys, String, accountTypes.map, $:sponsorAccountPanels |
| JS01 | `renderSponsorPanels.event:b.addEventListener:click` | L1048–1048:84 | Registered click event handler; inspect corresponding event index | Number, calculate, renderSponsorPanels, sponsorData..accounts.push |
| JS01 | `renderSponsorPanels.event:b.addEventListener:click` | L1049–1049:87 | Registered click event handler; inspect corresponding event index | Number, calculate, renderSponsorPanels, sponsorData.si.accounts.push, sponsorData.si.accounts.splice |
| JS01 | `renderSponsorPanels.event:el.addEventListener:input` | L1050–1050:80 | Registered input event handler; inspect corresponding event index | .filter, .forEach, .includes, .querySelector, Number, Object.keys, String, calculate, el.closest, k.includes |
| JS01 | `accountTotals` | L1053–1053:1 | Aggregate balances and maturity categories | $, .forEach, .toLocaleString, Math.max, Math.round, Number, activeSponsors, bdtMoney, daysLeft, fxRate |
| JS01 | `accountTotals.setv` | L1053–1053:486 | Set related DOM summary value | $, .toLocaleString, Math.round, bdtMoney, fxRate, id.replace |
| JS01 | `updateAccountSummary` | L1054–1054:1 | Render per-sponsor summary | $, .toFixed, Math.max, accountTotals, bdtMoney, fxRate, num, setv, $:other, $:savingsShare, $:sponsorAvailable, $:unmatured, num:savingsTarget |
| JS01 | `updateAccountSummary.setv` | L1054–1054:163 | Set related DOM summary value | $, bdtMoney |
| JS01 | `newIncome` | L1059–1059:17 | Create income item |  |
| JS01 | `incomeAnnual` | L1060–1060:1 | Annualize item and rental tenants | .reduce, Array.from, Math.floor, Math.max, Math.min, Number, v |
| JS01 | `incomeAnnual.v` | L1060–1060:34 | Read/normalize value within surrounding scope | Math.max, Number |
| JS01 | `oldIncome` | L1061–1061:1 | Normalize/migrate legacy income | .filter, .map, Object.keys, String, list, newIncome, q.filter, q.reduce, t.every, t.map |
| JS01 | `renderTenants` | L1062–1063:1 | Render rental tenant details | .join, Array.from, Math.floor, Math.max, Math.min, Number, card.querySelector, updateBDTInputHints |
| JS01 | `renderIncomeList` | L1064–1072:1 | Render dynamic income items | $, .filter, .join, Number, Object.keys, document.createElement, free.map, incomeItems.forEach, incomeItems.some, opt, $:incomeAdd, $:incomeList, $:incomePick, $:incomeSponsor |
| JS01 | `renderIncomeList.opt` | L1064–1064:82 | Generate income select options |  |
| JS01 | `renderIncomeList.val` | L1064–1064:155 | Read field value | Number |
| JS01 | `incomeEdit` | L1073–1074:1 | Update dynamic income item | .fill, Array, Math.min, Number, calculate, el.closest, renderTenants |
| JS01 | `incomeChanged` | L1076–1076:21 | Repaint/recalculate after income change | $, .dispatchEvent, calculate, renderIncomeList, $:incomeList |
| JS01 | `event:.addEventListener:change` | L1077–1077:46 | Registered change event handler; inspect corresponding event index | renderIncomeList |
| JS01 | `event:.addEventListener:click` | L1078–1078:41 | Registered click event handler; inspect corresponding event index | $, incomeChanged, incomeItems.push, newIncome, $:incomePick, $:incomeSponsor |
| JS01 | `event:.addEventListener:click` | L1079–1079:42 | Registered click event handler; inspect corresponding event index | b.closest, e.target.closest, incomeChanged, incomeItems.splice |
| JS01 | `renderIncomeSources` | L1080–1080:1 | Legacy empty renderer |  |
| JS01 | `list` | L1081–1081:12 | Parse/normalize legacy list | .map, .split, Math.max, Number, String, x.trim |
| JS01 | `workResult` | L1082–1095:1 | Compute student work estimates and validity | $, .value.trim, Number, Number.isFinite, keys.map, part, raw.every, raw.map |
| JS01 | `workResult.part` | L1088–1092:2 | Compute work class/holiday segment |  |
| JS01 | `drawWork` | L1098–1119:1 | Render work table and warnings | $, .join, .toLocaleString, Math.round, body.replaceChildren, cad, f, fmt, fxRate, mean, $:wkA, $:wkWarn |
| JS01 | `drawWork.cad` | L1106–1106:12 | CAD formatter (scope-specific) | v.toLocaleString |
| JS01 | `drawWork.tk` | L1106–1106:77 | BDT formatter in surrounding calculation | .toLocaleString, Math.round |
| JS01 | `drawWork.fmt` | L1106–1106:126 | Formatting helper (scope-specific) | v.toLocaleString |
| JS01 | `drawWork.mean` | L1108–1108:13 | Compute work period mean |  |
| JS01 | `drawWork.row` | L1109–1109:12 | Construct row in surrounding function | f |
| JS01 | `calculate` | L1138–1376:1 | Main assessment engine; see CALC-01 through CALC-13 | $, .concat, .every, .fill, .filter, .flatMap, .forEach, .includes, .join, .map, $:agreement, $:allocationRows, $:annualTuition, $:arrivalBudgetConfirmed, $:arrivalTable, $:bankLoanAmount, $:childrenCount, $:currentMaturedDisplay |
| JS01 | `calculate.sum` | L1146–1146:12 | Aggregate values in surrounding function | a.reduce |
| JS01 | `calculate.tk` | L1191–1191:11 | BDT formatter in surrounding calculation | .toLocaleString, Math.round |
| JS01 | `calculate.valid` | L1196–1196:34 | Validate value in FDR calculation |  |
| JS01 | `calculate.dateLabel` | L1210–1210:18 | Scoped handler/helper; inspect owner | dateText, toDate |
| JS01 | `calculate.cell` | L1222–1222:14 | Build liquid table cell | .split, money |
| JS01 | `calculate.badge` | L1223–1223:15 | Build funding status badge |  |
| JS01 | `calculate.allocate` | L1244–1244:17 | Allocate own then investor to cost bucket | Math.min |
| JS01 | `calculate.taxOf` | L1260–1260:14 | Sponsor-specific estimated tax | Math.min, estimateTax |
| JS01 | `calculate.B0` | L1262–1262:11 | BDT formatted display | bdtMoney |
| JS01 | `calculate.signed` | L1262–1262:33 | Format positive/negative balances | B0, Math.abs |
| JS01 | `calculate.at` | L1266–1266:39 | Model net income at hypothetical gross | .map, Object.entries, Object.fromEntries, per.map, sum, taxOf |
| JS01 | `calculate.solve` | L1266–1266:234 | Bisection search for gross income required | Math.ceil, at |
| JS01 | `calculate.line` | L1269–1269:13 | Build income output line | B0 |
| JS01 | `calculate.incomeMetric` | L1271–1271:21 | Build income comparison metric | signed |
| JS01 | `calculate.tk` | L1285–1285:11 | BDT formatter in surrounding calculation | .toLocaleString, Math.round |
| JS01 | `calculate.w` | L1285–1285:58 | Amount words helper | bdtInWords |
| JS01 | `calculate.cad` | L1285–1285:109 | CAD formatter (scope-specific) | .toLocaleString, Math.round |
| JS01 | `calculate.row` | L1286–1286:12 | Construct row in surrounding function | cad, tk |
| JS01 | `calculate.cat` | L1287–1287:12 | Arrival cost category |  |
| JS01 | `calculate.sum` | L1288–1288:12 | Aggregate values in surrounding function | tk, w |
| JS01 | `calculate.inCad` | L1289–1289:14 | Convert BDT cost to CAD | num |
| JS01 | `calculate.total` | L1292–1292:14 | Sum arrival table values | a.reduce |
| JS01 | `calculate.amountRow` | L1303–1303:18 | Build overview amount row | .split, B0, money |
| JS01 | `calculate.moneyTable` | L1304–1304:19 | Build overview monetary table |  |
| JS01 | `calculate.overviewIncomeRow` | L1305–1305:26 | Build overview income row | B0 |
| JS01 | `event:.addEventListener:change` | L1377–1377:45 | Registered change event handler; inspect corresponding event index | calculate, renderIncomeList, renderSponsorPanels |
| JS01 | `event:a.addEventListener:click` | L1380–1380:80 | Registered click event handler; inspect corresponding event index | .forEach, a.classList.add, document.querySelectorAll, x.classList.remove, document.querySelectorAll:.side-nav a |
| JS01 | `event:.addEventListener:input` | L1382–1382:39 | Registered input event handler; inspect corresponding event index | $, calculate, $:classStart, $:intake |
| JS01 | `event:.addEventListener:input` | L1382–1382:164 | Registered input event handler; inspect corresponding event index | $, calculate, $:parent1, $:parent2 |
| JS01 | `event:.addEventListener:change` | L1383–1383:39 | Registered change event handler; inspect corresponding event index | $, calculate, workWages..toFixed, $:wkProv, $:wkWage |
| JS01 | `event:.addEventListener:change` | L1384–1384:41 | Registered change event handler; inspect corresponding event index | calculate, syncTuitionMode |
| JS01 | `event:.addEventListener:change` | L1385–1385:44 | Registered change event handler; inspect corresponding event index | calculate, syncTuitionMode |
| JS01 | `syncTuitionMode` | L1386–1391:1 | Synchronize input mode and visible year fields | $, $:annualTuitionWrap, $:customTuitionFields, $:duration, $:tuitionMode, $:year4TuitionWrap |
| JS01 | `event:.addEventListener:click` | L1392–1399:38 | Registered click event handler; inspect corresponding event index | .forEach, .join, .map, .replaceAll, Object.entries, String, URL.createObjectURL, a.click, activeSponsors, collectAssessment, document.querySelectorAll:#incomeRows tr,#allocationRows tr |
| JS02 | `IIFE.recent` | L1416–1416:16 | Validate provider rate date freshness | Date.now, Date.parse, Number.isFinite |
| JS02 | `IIFE.getJSON` | L1417–1421:3 | Fetch provider with timeout | c.abort, clearTimeout, fetch, r.json, setTimeout |
| JS02 | `IIFE.getJSON.timer:setTimeout` | L1418–1418:48 | Scheduled callback; inspect enclosing lifecycle | c.abort |
| JS02 | `IIFE.frankfurter` | L1422–1427:3 | Resolve Frankfurter rate | .concat, .find, getJSON, recent |
| JS02 | `IIFE.event:input.addEventListener:input` | L1439–1442:34 | Registered input event handler; inspect corresponding event index | describeFx, fxMeta, validFx |
| JS02 | `IIFE.event:input.addEventListener:blur` | L1443–1445:33 | Registered blur event handler; inspect corresponding event index | calculate, normalizeFx, validFx |
| JS02 | `IIFE.update` | L1446–1464:3 | Update live/fallback FX with revision guard | String, calculate, document.getElementById, fxMeta, fxRate, fxText, input.dispatchEvent, load, normalizeFx, r.rate.toFixed, document.getElementById:fxOrigin |
| JS03 | `IIFE.read` | L1477–1477:1 | Read persisted JSON safely | JSON.parse, localStorage.getItem |
| JS03 | `IIFE.write` | L1478–1478:13 | Write local storage | JSON.stringify, localStorage.setItem |
| JS03 | `IIFE.copy` | L1479–1479:12 | Deep clone JSON state | JSON.parse, JSON.stringify |
| JS03 | `IIFE.real` | L1484–1484:12 | Normalize profile store | .filter, Object.entries |
| JS03 | `IIFE.cur` | L1485–1485:11 | Current profile accessor |  |
| JS03 | `IIFE.setAppTheme` | L1516–1516:1 | Device theme | .includes, .setAttribute, document.querySelector, localStorage.setItem, document.querySelector:meta[name=theme-color] |
| JS03 | `IIFE.event:themeSelect.addEventListener:change` | L1517–1517:180 | Scoped handler/helper; inspect owner | setAppTheme |
| JS03 | `IIFE.event:.addEventListener:click` | L1518–1521:59 | Registered click event handler; inspect corresponding event index | confirmModal, loadNewest, say |
| JS03 | `IIFE.event:.addEventListener:click` | L1522–1541:60 | Registered click event handler; inspect corresponding event index | .value.trim, JSON.stringify, bar.querySelector, call, encodeURIComponent, fetch, show, v |
| JS03 | `IIFE.event:.addEventListener:click.v` | L1523–1523:72 | Read/normalize value within surrounding scope | .value.trim, bar.querySelector |
| JS03 | `IIFE.event:.addEventListener:click.show` | L1525–1525:14 | Update associated status/UI (scope-specific) |  |
| JS03 | `IIFE.event:.addEventListener:click.call` | L1528–1528:14 | Connection test API request | JSON.stringify, fetch |
| JS03 | `IIFE.q` | L1542–1542:9 | Profile toolbar element query | bar.querySelector |
| JS03 | `IIFE.say` | L1543–1543:1 | Toolbar message | q, q:msg |
| JS03 | `IIFE.persist` | L1544–1544:1 | Save local profile/draft state | write |
| JS03 | `IIFE.blank` | L1546–1558:1 | Create blank assessment (default/migration review) | .forEach, .includes, Object.assign, Object.keys, collectAssessment, copy, document.getElementById |
| JS03 | `IIFE.idFor` | L1559–1562:1 | Create unique profile ID | .replace, .toLowerCase, name.normalize |
| JS03 | `IIFE.paint` | L1563–1568:1 | Render profile picker | .add, .forEach, Object.entries, cur, document.querySelector, q, document.querySelector:.brand-name, q:pick |
| JS03 | `IIFE.sig` | L1569–1569:11 | State signature | JSON.stringify |
| JS03 | `IIFE.capture` | L1570–1579:1 | Capture form; compare meaningful dirty state | .forEach, .trim, JSON.stringify, collectAssessment, copy, core, cur, paint, persist, sig |
| JS03 | `IIFE.capture.core` | L1574–1574:14 | Canonical dirty-check fields | .forEach, JSON.stringify, copy, sp.accounts.forEach |
| JS03 | `IIFE.show` | L1580–1583:1 | Update associated status/UI (scope-specific) | applyAssessment, capture, collectAssessment, copy, cur, paint, persist |
| JS03 | `IIFE.optionModal` | L1585–1599:1 | Select-option dialog | .remove, d.close, d.querySelector, d.showModal, document.body.append, document.createElement, document.createTextNode, document.getElementById, done, l.append, document.getElementById:pickDialog |
| JS03 | `IIFE.optionModal..onclick` | L1596–1596:40 | Scoped dialog/action event callback | d.close |
| JS03 | `IIFE.optionModal..onclick` | L1597–1597:40 | Scoped dialog/action event callback | d.close, done, list.querySelector |
| JS03 | `IIFE.confirmModal` | L1600–1607:1 | Confirmation dialog | .remove, d.close, d.querySelector, d.showModal, document.body.append, document.createElement, document.getElementById, done, document.getElementById:pickDialog |
| JS03 | `IIFE.confirmModal..onclick` | L1605–1605:40 | Scoped dialog/action event callback | d.close |
| JS03 | `IIFE.confirmModal..onclick` | L1605–1605:91 | Scoped dialog/action event callback | d.close, done |
| JS03 | `IIFE.download` | L1608–1613:1 | JSON Blob download | .padStart, JSON.stringify, String, URL.createObjectURL, URL.revokeObjectURL, a.click, a.remove, document.body.appendChild, document.createElement, name.replace |
| JS03 | `IIFE.download.timer:setTimeout` | L1612–1612:106 | Scheduled callback; inspect enclosing lifecycle | URL.revokeObjectURL |
| JS03 | `IIFE.enc` | L1614–1614:11 | UTF-8 base64 encode | .encode, .join, Array.from, String.fromCharCode, btoa |
| JS03 | `IIFE.dec` | L1615–1615:11 | UTF-8 base64 decode | .decode, Uint8Array.from, atob, c.charCodeAt, s.replace |
| JS03 | `IIFE.api` | L1617–1625:1 | GitHub Contents API wrapper | Date.now, JSON.stringify, encodeURIComponent, fetch, r.json |
| JS03 | `IIFE.stamp` | L1626–1629:13 | Snapshot timestamp | .padStart, String, d.getDate, d.getFullYear, d.getHours, d.getMinutes, d.getMonth, d.getSeconds |
| JS03 | `IIFE.masterData` | L1630–1632:1 | Build master JSON from current or saved profiles | .map, .toISOString, real |
| JS03 | `IIFE.putUnique` | L1634–1641:1 | Write unique remote snapshot | .padStart, Array.isArray, JSON.stringify, String, api, enc, list.map, names.includes, stamp |
| JS03 | `IIFE.putMaster` | L1642–1649:1 | Write master snapshot | .padStart, Array.isArray, JSON.stringify, String, api, enc, list.map, masterData, names.includes, stamp |
| JS03 | `IIFE.ensureProfile` | L1650–1657:1 | Ensure current profile exists | .trim, capture, cur, idFor, paint, persist |
| JS03 | `IIFE.saveSelected` | L1658–1666:1 | Persist selected profile locally/remotely | capture, copy, paint, persist, putMaster, putUnique, sig |
| JS03 | `IIFE.ready` | L1667–1667:1 | Remote config readiness |  |
| JS03 | `IIFE.loadNewest` | L1669–1734:1 | Restore newest valid snapshots, fallback and merge | Array.isArray, JSON.parse, Object.entries, Object.keys, api, applyAssessment, c.file.name.match, candidates.forEach, candidates.push, collectAssessment, q:retry |
| JS03 | `IIFE.add` | L1737–1744:6 | Create/duplicate student profile | .catch, .trim, .value.trim, applyAssessment, blank, capture, copy, cur, idFor, persist, q:dup, q:name |
| JS03 | `IIFE.export` | L1745–1752:9 | Export current/master profile JSON | .map, capture, download, masterData, optionModal, real |
| JS03 | `IIFE.impSingle` | L1753–1753:12 | Open single JSON file picker | pickStudentImport |
| JS03 | `IIFE.impMaster` | L1754–1754:12 | Open master JSON file picker | .click, q, q:masterFile |
| JS03 | `IIFE.del` | L1755–1755:6 | Start deletion selection | openDelete |
| JS03 | `IIFE.cfg` | L1756–1756:6 | Toggle settings/config view | q, q:cfgbox |
| JS03 | `IIFE.retry` | L1757–1757:8 | Retry pending remote operation | loadNewest, q, q:retry |
| JS03 | `IIFE.savecfg` | L1758–1762:10 | Save GitHub settings | .forEach, bar.querySelector, bar.querySelectorAll, el.value.trim, localStorage.removeItem, q, say, write, q:cfgbox |
| JS03 | `IIFE.pickStudentImport` | L1764–1775:1 | Choose student import options | .click, .map, blank, idFor, name.trim, optionModal, options.push, prompt, q, real, q:singleFile |
| JS03 | `IIFE.event:.addEventListener:change` | L1777–1787:43 | Registered change event handler; inspect corresponding event index | .trim, JSON.parse, capture, confirm, file.text, say, show |
| JS03 | `IIFE.event:.addEventListener:change` | L1788–1807:43 | Registered change event handler; inspect corresponding event index | .join, Array.isArray, JSON.parse, capture, confirmModal, copy, file.text, list.map, m.students.filter, paint |
| JS03 | `IIFE.openDelete` | L1809–1856:1 | Select profile/file deletions | .map, .remove, Object.keys, blank, boxes.filter, boxes.forEach, capture, d.close, d.querySelector, d.showModal, document.getElementById:pickDialog |
| JS03 | `IIFE.openDelete.sync` | L1827–1833:14 | Sync selected items/checkbox state | boxes.filter |
| JS03 | `IIFE.openDelete.all.onchange` | L1834–1834:16 | Scoped dialog/action event callback | boxes.forEach, sync |
| JS03 | `IIFE.openDelete..onclick` | L1836–1836:40 | Scoped dialog/action event callback | d.close |
| JS03 | `IIFE.openDelete..onclick` | L1837–1854:40 | Scoped dialog/action event callback | .map, Object.keys, blank, boxes.filter, d.close, deleteStudentFiles, persist, putMaster, real, say |
| JS03 | `IIFE.deleteEntry` | L1857–1863:1 | Delete selected remote entry | Array.isArray, api |
| JS03 | `IIFE.deleteStudentFiles` | L1864–1868:1 | Delete student snapshot files | Array.isArray, api |
| JS03 | `IIFE.event:bar.addEventListener:click` | L1870–1870:30 | Registered click event handler; inspect corresponding event index | acts., e.target.closest |
| JS03 | `IIFE.event:.addEventListener:change` | L1873–1873:37 | Registered change event handler; inspect corresponding event index | show |
| JS03 | `IIFE.timer:setInterval` | L1879–1879:13 | Scheduled callback; inspect enclosing lifecycle | capture |
| JS03 | `IIFE.event:addEventListener:beforeunload` | L1880–1883:33 | Registered beforeunload event handler; inspect corresponding event index | .some, Object.values, capture, e.preventDefault |
| JS03 | `IIFE.event:r.addEventListener:click` | L1886–1889:89 | Registered click event handler; inspect corresponding event index | applyAssessment, blank, capture, confirm, cur, say |
| JS03 | `IIFE.event:floatingCalc.addEventListener:click` | L1901–1901:39 | Registered click event handler; inspect corresponding event index | openCalculator |
| JS03 | `IIFE.queued` | L1903–1903:14 | Pending-save state | .then, queue.catch, saveSelected |
| JS03 | `IIFE.note` | L1904–1904:12 | Display autosave status | floating.querySelector |
| JS03 | `IIFE.edited` | L1907–1907:14 | Debounced profile edit capture | Date.now, pending.add |
| JS03 | `IIFE.event:form.addEventListener:click` | L1910–1910:31 | Registered click event handler; inspect corresponding event index | e.target.closest, edited |
| JS03 | `IIFE.timer:setInterval` | L1911–1920:13 | Scheduled callback; inspect enclosing lifecycle | .filter, Date.now, capture, ensureProfile, note, pending.add, pending.clear, pending.delete, queued, ready |
| JS03 | `IIFE.event:.addEventListener:click` | L1921–1931:59 | Registered click event handler; inspect corresponding event index | .map, capture, ensureProfile, floating.querySelector, note, optionModal, queued, real, show |
| JS04 | `IIFE.esc` | L1939–1939:11 | Escape HTML text | .replace, String |
| JS04 | `IIFE.rate` | L1940–1940:12 | Read effective FX for display | fxRate |
| JS04 | `IIFE.cadF` | L1941–1941:12 | Display CAD value | .format |
| JS04 | `IIFE.bdtF` | L1942–1942:12 | Display BDT value | .format |
| JS04 | `IIFE.num` | L1943–1943:11 | Parse numeric field with safe fallback | Number, s.replace |
| JS04 | `IIFE.split` | L1944–1953:1 | Parse formatted money text into cells | bdtF, cadF, num, rate, t.match, text.trim |
| JS04 | `IIFE.cells` | L1954–1956:13 | Build table cells | .slice, .trim, Number, esc, p.1.replace, short, split |
| JS04 | `IIFE.table` | L1957–1957:13 | Create generated table (display or reports by scope) |  |
| JS04 | `IIFE.place` | L1958–1962:1 | Insert generated view beside original | anchor.before, anchor.parentElement.querySelector, document.createElement |
| JS04 | `IIFE.lines` | L1963–1970:1 | Convert summaries into display rows | .join, .map, .replace, cells, esc, getLabel, getValue, items.filter, seen.add, seen.has |
| JS04 | `IIFE.short` | L1971–1977:13 | Short currency hint | .forEach, Math.abs, Math.floor, Math.round, parts.join, parts.push |
| JS04 | `IIFE.inputHint` | L1978–1984:1 | Attach amount hint | Number, bdtF, cadF, document.createElement, document.getElementById, el.after, el.parentElement.querySelector, rate, short |
| JS04 | `IIFE.IIFE.wrap` | L1987–1987:14 | Wrap text within width (scope-specific) | document.getElementById |
| JS04 | `IIFE.render` | L1996–2043:1 | Refresh display adapter generated views | .cloneNode, .forEach, .join, .map, Math.round, Number, T.gross.slice, a.reduce, bdtF, body.closest, document.getElementById:allocationRows, document.getElementById:living, document.getElementById:tuitionMultiplyNote, document.getElementById:tuitionTotalCAD |
| JS04 | `IIFE.render.value` | L2010–2010:17 | Read original financial output for display | .cloneNode, el.querySelector, v.querySelector, v.textContent.trim, w.remove, w.textContent.trim, words.replace |
| JS04 | `IIFE.render.sum` | L2029–2029:92 | Aggregate values in surrounding function | a.reduce |
| JS04 | `IIFE.render.words` | L2037–2037:17 | Currency words helper | Math.round, rate, short |
| JS04 | `IIFE.timer:setTimeout` | L2045–2045:72 | Scheduled callback; inspect enclosing lifecycle | render |
| JS04 | `IIFE.watch` | L2046–2046:13 | Observe source DOM mutations | obs.observe |
| JS04 | `IIFE.event:main.addEventListener:input` | L2047–2047:31 | Registered input event handler; inspect corresponding event index | setTimeout |
| JS05 | `IIFE.route` | L2055–2060:1 | Toggle desktop settings route | .forEach, a.classList.toggle, document.body.classList.toggle, document.getElementById, document.querySelectorAll, location.hash.slice, scrollTo, t.scrollIntoView, document.querySelectorAll:.side-nav a |
| JS06 | `pickModal` | L2066–2079:1 | Multi-select original cards for print | .map, .remove, boxes.filter, boxes.forEach, d.close, d.querySelector, d.showModal, document.body.append, document.createElement, document.createTextNode, document.getElementById:pickDialog |
| JS06 | `pickModal.sync` | L2074–2074:14 | Sync selected items/checkbox state | boxes.filter |
| JS06 | `pickModal.all.onchange` | L2075–2075:16 | Scoped dialog/action event callback | boxes.forEach, sync |
| JS06 | `pickModal..onclick` | L2076–2076:40 | Scoped dialog/action event callback | d.close |
| JS06 | `pickModal.ok.onclick` | L2077–2077:14 | Scoped dialog/action event callback | .map, boxes.filter, d.close, done |
| JS06 | `openPrint` | L2080–2089:1 | Prepare selected cards then invoke browser print | .append, .textContent.trim, .value.trim, String, c.classList.toggle, c.querySelector, cards.forEach, cards.map, document.createElement, document.getElementById, document.getElementById:printName, document.getElementById:studentName, document.querySelector:.brand-name, document.querySelector:header, document.querySelectorAll:main section&gt;.card |
| JS06 | `event:addEventListener:afterprint` | L2090–2090:31 | Registered afterprint event handler; inspect corresponding event index | .forEach, c.classList.remove, document.querySelectorAll, document.querySelectorAll:.print-skip |
| JS06 | `openCalculator` | L2092–2188:1 | Open isolated calculator/date tools | .classList.add, .click, .find, .forEach, .remove, .slice, .test, Date.UTC, Math.abs, Math.floor, document.getElementById:calculatorDialog |
| JS06 | `openCalculator.setExpression` | L2128–2130:23 | Update calculator expression |  |
| JS06 | `openCalculator.tab.onclick` | L2132–2135:17 | Scoped dialog/action event callback | .forEach, d.querySelectorAll, x.classList.toggle |
| JS06 | `openCalculator..onclick` | L2138–2138:43 | Scoped dialog/action event callback | d.close |
| JS06 | `openCalculator.button.onclick` | L2141–2156:20 | Scoped dialog/action event callback | .test, Number, Number.isFinite, Number.isInteger, String, evaluateExpression, expression.value.slice, setExpression, value.toFixed |
| JS06 | `openCalculator.event:d.addEventListener:keydown` | L2159–2165:32 | Scoped handler/helper; inspect owner | .click, .find, .test, d.querySelector, d.querySelectorAll, e.preventDefault, e.stopPropagation |
| JS06 | `openCalculator.iso` | L2168–2168:13 | Format date calculator date | .slice, d.toISOString |
| JS06 | `openCalculator..onclick` | L2171–2186:46 | Scoped dialog/action event callback | Math.abs, Math.floor, Math.max, Math.min, Math.round, addMonths, d.querySelector, end.getUTCFullYear, end.getUTCMonth, start.getUTCFullYear |
| JS06 | `evaluateExpression` | L2190–2234:1 | Recursive arithmetic parser entrypoint | .replace, .test, Number, String, parseExpression, parseFactor, parseNumber, parseTerm, peek, text.slice |
| JS06 | `evaluateExpression.peek` | L2193–2193:14 | Inspect next token |  |
| JS06 | `evaluateExpression.parseNumber` | L2194–2202:21 | Parse numeric token | .test, Number, peek, text.slice |
| JS06 | `evaluateExpression.parseFactor` | L2203–2209:21 | Parse unary/parenthesized factor | .test, parseExpression, parseFactor, parseNumber, peek |
| JS06 | `evaluateExpression.parseTerm` | L2210–2220:19 | Handle multiplication/division | parseFactor, peek |
| JS06 | `evaluateExpression.parseExpression` | L2221–2229:25 | Handle addition/subtraction | parseTerm, peek |
| JS07 | `IIFE.icon` | L2256–2256:12 | Generate mobile icon markup |  |
| JS07 | `IIFE.cardOf` | L2265–2265:14 | Resolve existing card | .closest, document.getElementById |
| JS07 | `IIFE.hashPage` | L2266–2266:16 | Resolve mobile route from hash | .find, Object.keys, groups.k.includes, location.hash.slice |
| JS07 | `IIFE.firstPanel` | L2271–2271:18 | Mobile accordion routing and visibility |  |
| JS07 | `IIFE.fromHash` | L2273–2277:1 | Mobile accordion routing and visibility | cardOf, firstPanel, hashPage, location.hash.slice, panelIds.includes |
| JS07 | `IIFE.closeMenu` | L2297–2297:1 | Close mobile drawer | drawer.close |
| JS07 | `IIFE.openMenu` | L2298–2298:1 | Open mobile drawer | document.body.classList.add, drawer.showModal, menuButton.setAttribute |
| JS07 | `IIFE.event:drawer.addEventListener:close` | L2299–2299:33 | Registered close event handler; inspect corresponding event index | document.body.classList.remove, menuButton.focus, menuButton.setAttribute |
| JS07 | `IIFE.event:drawer.addEventListener:click` | L2300–2300:33 | Registered click event handler; inspect corresponding event index | b.classList.contains, closeMenu, drawer.getBoundingClientRect, e.target.closest, go |
| JS07 | `IIFE.event:bar.addEventListener:click` | L2301–2301:30 | Registered click event handler; inspect corresponding event index | .click, document.getElementById, document.querySelector, e.target.closest, go, openMenu, document.getElementById:floatingCalc, document.querySelector:#floatingSave button |
| JS07 | `IIFE.apply` | L2302–2317:1 | Apply current mobile page visibility | .classList.toggle, .forEach, String, b.removeAttribute, b.setAttribute, bank.classList.toggle, btn.setAttribute, document.body.classList.toggle, document.getElementById, drawer.querySelectorAll, document.getElementById:githubBar |
| JS07 | `IIFE.focusPanel` | L2318–2318:1 | Mobile accordion routing and visibility | el.scrollIntoView, headings.get, requestAnimationFrame |
| JS07 | `IIFE.go` | L2319–2325:1 | Navigate mobile page/hash | closeMenu, document.body.classList.remove, firstPanel, focusPanel, history.replaceState, refresh, scrollTo |
| JS07 | `IIFE.event:grid.addEventListener:click` | L2326–2330:31 | Mobile accordion routing and visibility | .find, Object.keys, b.scrollIntoView, e.target.closest, focusPanel, groups.k.includes, refresh |
| JS07 | `IIFE.event:addEventListener:hashchange` | L2331–2331:31 | Registered hashchange event handler; inspect corresponding event index | focusPanel, fromHash, refresh |
| JS07 | `IIFE.val` | L2332–2332:11 | Read field value | .trim, document.getElementById |
| JS07 | `IIFE.filled` | L2333–2333:14 | Evaluate mobile card completeness | .some, .test, document.querySelectorAll |
| JS07 | `IIFE.draw` | L2334–2348:1 | Render mobile home/nav cards | .contains, .every, .filter, .find, .join, Object.keys, cardOf, document.getElementById, document.querySelectorAll, filled, document.getElementById:sponsorTargetTotalBDT, document.querySelectorAll:.warnbox |
| JS07 | `IIFE.event:home.addEventListener:click` | L2349–2349:31 | Registered click event handler; inspect corresponding event index | e.target.closest, go |
| JS07 | `IIFE.status` | L2350–2363:1 | Refresh mobile header/save status | .test, .textContent.trim, bar.querySelector, document.querySelector, el.querySelector, label.replace, val, document.querySelector:#floatingSave [data-k=saveMsg], document.querySelector:#githubBar [data-k=pick], val:studentName |
| JS07 | `IIFE.refresh` | L2364–2364:1 | Refresh mobile UI | apply, draw, status |
| JS07 | `IIFE.event:addEventListener:?` | L2365–2365:62 | Registered ? event handler; inspect corresponding event index | setTimeout |
| JS07 | `IIFE.event:mq.addEventListener:change` | L2368–2368:30 | Registered change event handler; inspect corresponding event index | closeMenu, document.body.classList.contains, fromHash, refresh |
| JS09 | `IIFE.$` | L2772–2772:9 | Find element by exact DOM ID | document.getElementById |
| JS09 | `IIFE.fmt` | L2772–2772:45 | Formatting helper (scope-specific) | .toLocaleString, Math.round, Number.isFinite |
| JS09 | `IIFE.cad` | L2772–2772:124 | CAD formatter (scope-specific) | fmt |
| JS09 | `IIFE.bdt` | L2772–2772:145 | BDT formatter | fmt |
| JS09 | `IIFE.both` | L2772–2772:167 | Format both CAD/BDT | bdt, cad |
| JS09 | `IIFE.txt` | L2773–2773:11 | Normalize report text | $, .value.trim |
| JS09 | `IIFE.displayDate` | L2773–2773:53 | Format report date |  |
| JS09 | `IIFE.norm` | L2786–2786:12 | Normalize identity for stable report doc key | .normalize, .toLowerCase, .trim, String |
| JS09 | `IIFE.buildReportData` | L2787–1394:1 | Generate personalized documents and report data | .filter, .forEach, .map, .slice, .toISOString, Object.keys, activeSponsors, add, c.fundDates.some, c.fundingParts.some, txt:institution, txt:intake, txt:program, txt:studentName, txt:studyLevel |
| JS09 | `IIFE.buildReportData.section` | L2791–2791:2 | Create report section (scope-specific) | sections.push |
| JS09 | `IIFE.buildReportData.add` | L2792–2792:2 | Add document to current report section and assign key/status | docs.push, s.docs.push, statusSet.includes |
| JS09 | `IIFE.el` | L2811–2811:10 | Create report element | document.createElement, parent.append |
| JS09 | `IIFE.table` | L2812–2812:13 | Create generated table (display or reports by scope) | el, headers.forEach, r.forEach, rows.forEach |
| JS09 | `IIFE.blocks` | L2813–2846:1 | Build shared screen/PDF content blocks | .join, .test, Math.max, String, b.push, bdt, both, c.fundDates.map, c.fundDates.some, c.fundingParts.map |
| JS09 | `IIFE.blocks.heading` | L2814–2814:30 | Create heading content block | b.push |
| JS09 | `IIFE.blocks.p` | L2814–2814:67 | Create paragraph block | b.push |
| JS09 | `IIFE.blocks.t` | L2814–2814:101 | Create table block | b.push |
| JS09 | `IIFE.blocks.section` | L2816–2816:16 | Create report section (scope-specific) | heading |
| JS09 | `IIFE.screen` | L2847–2860:1 | Render report screen and document controls | $, b.rows.forEach, blocks, buildReportData, cell.replaceChildren, el, root.replaceChildren, select.setAttribute, table, $:studentReport |
| JS09 | `IIFE.event:.addEventListener:change` | L2862–2862:46 | Registered change event handler; inspect corresponding event index | $, .dispatchEvent, .querySelector, buildReportData, $:studentReport |
| JS09 | `IIFE.makePdf` | L2863–2882:1 | Generate PDF from shared report blocks | .map, .replace, .test, Error, Math.max, Math.min, String, b.rows.map, blocks, bs.forEach |
| JS09 | `IIFE.makePdf.font` | L2868–2868:21 | Set jsPDF font/style | doc.setFont, doc.setFontSize, doc.setTextColor |
| JS09 | `IIFE.makePdf.clean` | L2869–2869:14 | Sanitize PDF text | .replace, String |
| JS09 | `IIFE.makePdf.wrap` | L2870–2870:13 | Wrap text within width (scope-specific) | clean, doc.splitTextToSize, font |
| JS09 | `IIFE.makePdf.page` | L2871–2871:13 | Create PDF page | doc.addPage |
| JS09 | `IIFE.makePdf.ensure` | L2872–2872:15 | Ensure vertical space before drawing | page |
| JS09 | `IIFE.makePdf.paragraph` | L2873–2873:2 | Render PDF paragraph | doc.text, ensure, font, wrap |
| JS09 | `IIFE.makePdf.rowInfo` | L2874–2874:2 | Measure PDF table row | Math.max, cells.map, lines.map, wrap |
| JS09 | `IIFE.makePdf.drawRow` | L2875–2875:2 | Draw PDF table row | doc.rect, doc.setDrawColor, doc.setFillColor, doc.setLineWidth, doc.text, font, info.lines.forEach |
| JS09 | `IIFE.makePdf.tableInfo` | L2876–2876:2 | Compute PDF table columns | .map, b.rows.map, rowInfo, rows.reduce |
| JS09 | `IIFE.makePdf.renderTable` | L2877–2877:2 | Render and paginate PDF table | Error, drawRow, ensure, page, tableInfo |
| JS09 | `IIFE.event:.addEventListener:click` | L2885–2885:51 | Registered click event handler; inspect corresponding event index | $, URL.createObjectURL, URL.revokeObjectURL, calculate, doc.output, document.createElement, document.createTextNode, makePdf, save.click, status.append, $:reportExportStatus |

## Registered listeners — original 50 literal registrations plus UX supplement

| Block/scope | Line | Event | Exact excerpt |
|---|---|---|---|
| JS01/ | L924:1 | input | `document.addEventListener('input',e=&gt;{if(e.target.matches('input[type=number]'))updateBDTInputHints(e.target.closest('.account-row,.sponsor-tax-card,.card')\|\|do` |
| JS01/ | L968:1 | change | `document.addEventListener('change',e=&gt;{const id=e.target.dataset&&(e.target.dataset.done\|\|e.target.dataset.date);if(id){const f=document.getElementById(id),n=ne` |
| JS01/renderSponsorPanels | L1048:57 | click | `b.addEventListener('click',()=&gt;{sponsorData[Number(b.dataset.addAccount)].accounts.push({type:'Savings Account',amount:0,age:0,unit:'months'});renderSponsorPane` |
| JS01/renderSponsorPanels | L1049:60 | click | `b.addEventListener('click',()=&gt;{const si=Number(b.dataset.removeAccount),ai=Number(b.dataset.ai);sponsorData[si].accounts.splice(ai,1);if(!sponsorData[si].accou` |
| JS01/renderSponsorPanels | L1050:52 | input | `el.addEventListener('input',()=&gt;{const si=Number(el.dataset.si),ai=Number(el.dataset.ai),a=sponsorData[si].accounts[ai];const newValue=['type','unit','start'].i` |
| JS01/ | L1075:1 | input | `$('incomeList').addEventListener('input',incomeEdit)` |
| JS01/ | L1075:54 | change | `$('incomeList').addEventListener('change',incomeEdit)` |
| JS01/ | L1077:1 | change | `$('incomeSponsor').addEventListener('change',()=&gt;renderIncomeList())` |
| JS01/ | L1078:1 | click | `$('incomeAdd').addEventListener('click',()=&gt;{const k=$('incomePick').value;if(k){incomeItems.push(newIncome(k,+$('incomeSponsor').value));incomeChanged()}})` |
| JS01/ | L1079:1 | click | `$('incomeList').addEventListener('click',e=&gt;{const b=e.target.closest('[data-remove]');if(b){incomeItems.splice(b.closest('[data-i]').dataset.i,1);incomeChanged` |
| JS01/ | L1377:1 | change | `$('sponsorCount').addEventListener('change',()=&gt;{renderSponsorPanels();renderIncomeList();calculate()})` |
| JS01/ | L1380:53 | click | `a.addEventListener('click',()=&gt;{document.querySelectorAll('.side-nav a').forEach(x=&gt;x.classList.remove('active'));a.classList.add('active')})` |
| JS01/ | L1381:55 | input | `el.addEventListener('input',calculate)` |
| JS01/ | L1382:2 | input | `$('intake').addEventListener('input',()=&gt;{$('classStart').value=$('intake').value?$('intake').value+'-01':'';calculate()})` |
| JS01/ | L1382:126 | input | `$('parent2').addEventListener('input',()=&gt;{if($('parent1').value===$('parent2').value)$('parent1').value=$('parent2').value==='Father'?'Mother':'Father';calcula` |
| JS01/ | L1383:1 | change | `$('wkProv').addEventListener('change',()=&gt;{$('wkWage').value=workWages[$('wkProv').value].toFixed(2);calculate()})` |
| JS01/ | L1384:1 | change | `$('duration').addEventListener('change',()=&gt;{syncTuitionMode();calculate()})` |
| JS01/ | L1385:1 | change | `$('tuitionMode').addEventListener('change',()=&gt;{syncTuitionMode();calculate()})` |
| JS01/ | L1392:1 | click | `$('csvBtn').addEventListener('click',()=&gt;{ const d=collectAssessment(),rows=[['Field','Value'],...Object.entries(d.fields).map(([k,v])=&gt;[k,v])]; activeSpons` |
| JS02/IIFE | L1439:3 | input | `input.addEventListener('input',()=&gt;{ if(!auto){fxRevision++;window.__autoRate=undefined;fxMeta(validFx(input.value)?'manual':'fallback');status.textContent` |
| JS02/IIFE | L1443:3 | blur | `input.addEventListener('blur',()=&gt;{ if(!validFx(input.value)){fxRevision++;normalizeFx();status.textContent='Invalid or blank rate restored to explicit old` |
| JS02/IIFE | L1465:3 | click | `btn.addEventListener('click',update)` |
| JS03/IIFE | L1517:142 | change | `themeSelect.addEventListener('change',()=&gt;setAppTheme(themeSelect.value))` |
| JS03/IIFE | L1518:1 | click | `bar.querySelector('[data-load]').addEventListener('click',()=&gt;{ if(!cfg.token){say('Enter your token and press Save settings first.');return} confirmModal` |
| JS03/IIFE | L1522:1 | click | `bar.querySelector('[data-check]').addEventListener('click',async e=&gt;{ const btn=e.currentTarget,out=bar.querySelector('[data-checkout]'),v=k=&gt;bar.querySelect` |
| JS03/IIFE | L1777:1 | change | `q('singleFile').addEventListener('change',async e=&gt;{ const file=e.target.files[0],id=e.target.dataset.target;e.target.value='';capture(); if(!file\|\|!id)re` |
| JS03/IIFE | L1788:1 | change | `q('masterFile').addEventListener('change',async e=&gt;{ const file=e.target.files[0];e.target.value='';if(!file)return; try{ const m=JSON.parse(await fi` |
| JS03/IIFE | L1870:1 | click | `bar.addEventListener('click',e=&gt;{const b=e.target.closest('[data-a]');if(b&&acts[b.dataset.a])acts[b.dataset.a]()})` |
| JS03/IIFE | L1873:1 | change | `q('pick').addEventListener('change',e=&gt;show(e.target.value))` |
| JS03/IIFE | L1880:1 | beforeunload | `addEventListener('beforeunload',e=&gt;{ capture(); if(Object.values(store.profiles).some(p=&gt;p.dirty)){e.preventDefault();e.returnValue=''} })` |
| JS03/IIFE | L1886:62 | click | `r.addEventListener('click',()=&gt;{ if(!confirm('Reset all fields for '+cur().name+'?'))return; applyAssessment(blank(cur().name));capture();say('Reset local` |
| JS03/IIFE | L1901:1 | click | `floatingCalc.addEventListener('click',()=&gt;{if(typeof openCalculator==='function')openCalculator()})` |
| JS03/IIFE | L1909:1 | input | `form.addEventListener('input',edited)` |
| JS03/IIFE | L1909:39 | change | `form.addEventListener('change',edited)` |
| JS03/IIFE | L1910:1 | click | `form.addEventListener('click',e=&gt;{if(e.target.closest('[data-add-account],[data-remove-account],#incomeAdd,[data-remove]'))edited(e)})` |
| JS03/IIFE | L1921:1 | click | `floating.querySelector('button').addEventListener('click',()=&gt;{ capture();ensureProfile(); if(!real().length){note('Student name likhun, tarpor Save chapu` |
| JS04/IIFE | L2047:1 | input | `main.addEventListener('input',()=&gt;setTimeout(render,0))` |
| JS05/IIFE | L2061:1 | hashchange | `addEventListener('hashchange',route)` |
| JS06/ | L2090:1 | afterprint | `addEventListener('afterprint',()=&gt;document.querySelectorAll('.print-skip').forEach(c=&gt;c.classList.remove('print-skip')))` |
| JS06/openCalculator | L2159:3 | keydown | `d.addEventListener('keydown',e=&gt;{ if(e.key==='Escape'\|\|e.ctrlKey\|\|e.metaKey\|\|e.altKey\|\|d.querySelector('[data-panel="number"]').hidden)return; const k` |
| JS07/IIFE | L2299:1 | close | `drawer.addEventListener('close',()=&gt;{document.body.classList.remove('m-menu-open');menuButton.setAttribute('aria-expanded','false');if(mq.matches)menuButton.foc` |
| JS07/IIFE | L2300:1 | click | `drawer.addEventListener('click',e=&gt;{const b=e.target.closest('button');if(b?.dataset.mPage)go(b.dataset.mPage);else if(b?.classList.contains('m-close'))closeMen` |
| JS07/IIFE | L2301:1 | click | `bar.addEventListener('click',e=&gt;{const b=e.target.closest('button');if(!b)return;switch(b.dataset.action){case'menu':openMenu();break;case'save':document.queryS` |
| JS07/IIFE | L2326:1 | click | `grid.addEventListener('click',e=&gt;{ const b=e.target.closest('button'); if(b?.dataset.acPanel){const id=b.dataset.acPanel;activePanel=activePanel===id?null:i` |
| JS07/IIFE | L2331:1 | hashchange | `addEventListener('hashchange',()=&gt;{if(!mq.matches)return;if(!location.hash&&tab==='settings'){tab='home';activePanel=null}else fromHash();refresh();if(activePan` |
| JS07/IIFE | L2349:1 | click | `home.addEventListener('click',e=&gt;{const b=e.target.closest('[data-m-page]');if(b)go(b.dataset.mPage)})` |
| JS07/IIFE | L2368:1 | change | `mq.addEventListener('change',()=&gt;{if(!mq.matches)closeMenu();else if(location.hash)fromHash();else if(tab==='settings'&&!document.body.classList.contains('view-` |
| JS07/IIFE | L2369:1 | load | `addEventListener('load',refresh)` |
| JS09/IIFE | L2862:1 | change | `$('studentReport').addEventListener('change',e=&gt;{const k=e.target.dataset.docKey;if(!k)return;docStatus[k]=e.target.value;const r=buildReportData();const stat=$` |
| JS09/IIFE | L2885:1 | click | `$('reportExportButtons').addEventListener('click',e=&gt;{const mode=e.target.dataset.reportPdf;if(!mode)return;try{calculate();const{doc,file}=makePdf(mode),status` |

## Raw data contract

At CALC-13-PUBLISH: 

```javascript
window.__calculation={method,years,tuition:[...tuition],award,living,fx,rateSource:$('fxOrigin').value,rateDate:$('fxRateDate').value,totalT,totalCost,targetCAD,target,targetGap,ownForTarget,investorForTarget,ownListed:acct.total,own,investor,investorListed:P,plannedGross,receivedGross,currentOwn,currentInvestor,currentGap,deposit,currentDeposit,plannedDeposit,arrivalReserve,arrivalTotal,refusalRefundTotal,otherCostTotal,paidOther,bankUpfront,ownDepositReserve,ownUpfrontNeed,ownUpfrontGap,ownUpfrontGapNow,ownMandatoryNeed,ownMandatoryGap,ownOtherGap,totalExtraFunding,ownCurrent:acct.current,ownProjected:acct.projected,autoSizingConservative:sizing.conservative,ownBudgetConfirmed:$('arrivalBudgetConfirmed').checked,fundingParts,short,remT,remL,G,tax,taxEstimate,override,family,householdNet,net,children,split,ready,needYear,required,bad,bal,worst,need:need.map((x,i)=>({...x,year:i+1})),fundDates,classStart:dateISO(dateInfo.start),cutoff:dateISO(dateInfo.cutoff),visa:dateISO(dateInfo.visa),latestOpening:dateISO(dateInfo.last),deadline,warnings:[...warns],programInputReady};
```

Formatted map M plus __R work fields remains CSV source; additionally direct fundingParts product records are exported as separate rows. REPORT-02 consumes raw __calculation and personalized docs. Always test numerical owner, not formatted strings.


## UX-01 exact addition / ownership supplement

| Block | Definition | Line | Function |
|---|---|---:|---|
| JS00/JS03 | `clear` | L575 | Dismiss keyed notice and timer |
| JS00/JS03 | `notify` | L576 | Status/error notification, persistent storage warning |
| JS00/JS03 | `download` | L588 | Blob download request and failure reporting |
| JS00/JS03 | `openHelp` | L623 | Read-only help dialog with focus return |
| JS00/JS03 | `init` | L633 | Decorate labels without moving them; result highlight |
| JS00/JS03 | `storageError` | L1475 | Persistent local storage warning |
| JS00/JS03 | `validStore` | L1476 | Protect unreadable profile store |

New runtime IDs: `uxNotices`, `uxHelpDialog`, `uxHelpTitle`, `uxHelpText`. Buttons use `data-help-for`; alerts use `data-notice` and `data-kind`. DOMContentLoaded installs the help buttons, per-button click opens help, dialog close restores focus, and MutationObserver highlights text changes without changing raw values. Existing direct labels are preserved. `assessmentUI` exposes notify/clear/download to owning JS01 (CSV), JS03 (profile/save/JSON), JS06 (print) and JS09 (PDF).

## r2 own-funding exact index supplement (I-53–I-57)

| Owner | Exact line | Responsibility |
|---|---:|---|
| `ownBankCosts(F,S,months)` | 1122 | One cost owner used by automatic sizing and final calculations; FDR upfront = max(margin, service), valid Savings costs included once. |
| `sizeInvestorForTarget(...)` | 1130 | Bounded integer proof gap with own-cost reserves; capped conservative estimate and warning on nonconvergence/cycle. |
| `ownMandatoryNeed`, `ownMandatoryGap` | 1170 | Full-program own-paid tuition and cost gap before future income. |
| `ownUpfrontNeed`, `ownUpfrontGap`, `ownUpfrontGapNow` | 1169 | Listed balance requirement; assess current and intake availability distinctly. |
| `allocate` | 1244 | All tuition from own balance only, then living; investor allocation prohibited in tuition bucket. |
| `totalExtraFunding` | 1255 | Mandatory own gap + remaining living gap; proof/academic/upfront gaps overlap. |
| `ownRows`, `#ownFundingPlan` | 1295–1296 | Render raw values; no secondary model. |
| `applyAssessment` legacy source review | 1006 | Archive old conflicting reserve/source, reset prior reconciliation flag, conservative unknown status for incompatible investor-paid record. |
| `blank(name)` defaults | 1546 | Clear new inputs/legacy review on new student; duplicates retain intended profile data. |
| `blocks(r,mode)` | 2813 | Both checklist and financial guide share raw own gaps; PDF and screen use same blocks. |

**Policy:** Every tuition dollar (including deposit) and every listed arrival/bank cost belongs to sponsor own funds, not borrowed investor principal. Living can use eligible investor support only after own tuition allocations. Method A/B controls the target alone; the spending rule is shared. The derived reserve is recomputed from existing cost lines and optional extra/paid-reflected inputs. Old separate-source/manual reserve is superseded; review historical backups. See BR-02/04/05/06/07 and regression F-30–F-40.
