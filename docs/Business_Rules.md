# Business Rules — current implemented planning model

Source: `index.html` · SHA-256 `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6`.

This document describes the current code and approved planning intent, **not official Canadian immigration rules, bank terms, Bangladesh tax law, wage rates or a guarantee of funding/visa outcome**. Defaults and estimates must be independently verified before real use. Do not change them without explicit approval. All internal monetary computations retain unrounded values unless the implemented formula explicitly rounds; formatting is presentation. BDT per CAD is the FX convention.

## BR-01 — Student, tuition and program costs (01)

Owner: CALC-01, `calculate()`, `syncTuitionMode()`.
- Same annual tuition repeats for the chosen duration; custom mode uses active year fields. Use only selected years. Living cost is per year.
- First-year scholarship is applied only in Yes mode and capped at first-year tuition. It reduces first-year tuition, not later tuition. Total tuition = sum of net tuition; total program cost = total net tuition + annual living × years. Tuition deposit is not a second scholarship or a reduction of full program cost.
- Living default is CAD 23,448 in this version (planning default, not independently verified). Reassess when policy/household assumptions change.
- `window.__tuition` contains gross/net arrays and award; `window.__calculation` is the raw cross-section owner.

## BR-02 — Internal required liquid funds target (02)

Owner: CALC-02/03.
- Method A: full program net tuition + 1 year living. Method B: net tuition of years 1–2 (year 2 contributes zero if unavailable) + 2 years living. These are internal counselor planning methods, not IRCC minimums.
- `plannedDeposit = min(entered tuition deposit, net year-1 tuition)`. Only explicitly paid statuses `paid` and `paidBefore` reduce target: `targetCAD = max(0, method tuition + method living - currentDeposit)`. `target = targetCAD × FX`.
- All tuition including deposit must come from own funds. Source is locked to own; new profiles default to `plannedOwn`. A planned payment remains in the target until actually paid and only own-funded deposit is removed from projected tuition. A listed balance before payment (`paidBefore`) is adjusted once; after-payment balance (`paid`) is not reduced again. Unknown payment is treated as planned. No separate/investor source choice.
- Sponsor planned deposit reserve affects allocation, not proof target balance unless paidBefore. Remaining mandatory bank upfront costs always reduce own available funds for the target. Other arrival expenses reduce own funds only after affirmative opt-in in Section 04. Investor proof-of-funds amount does not pay any tuition or expenses; no investor-deposit branch.

## BR-03 — Sponsor funds and planning dates (03A/03C)

Owner: DATE-01, sponsor/account workflow and CALC-02/06.
- Own listed, current started, currently 180-day matured, pending, and projected by intake are different measures. Savings subtotal and savings target are separate from total listed balance. A future opening cannot be current funds.
- Exact class start preferred; month selection falls back to the first of the month. Plan: visa submission = class start −45 days; preparation holding cutoff = class start −65 days; latest qualifying opening = class start −245 days. These are planning offsets.
- Holding maturity = start date +180 days. This is separate from contractual term maturity. Contract maturity uses calendar months, clamping end-of-month to the last valid day. Days held use current local calendar date normalized to UTC midnight; future starts show zero elapsed and separate days until opening.
- Target-qualifying own accounts require recorded start/maturity by cut-off. Projection for study allocation uses starts by intake (not necessarily holding qualification). Missing or late openings are warned; don't present projection as current cash.
- Today/current view uses assessment day, not intake. Historical age-only accounts may retain an age fallback; qualify by cutoff only when actual opening is supplied.

## BR-04 — Investor support products (03B)

Owner: `supportPlan`, `supportEligible`, `supportCurrent`, CALC-03/04/05.
- Storage/form IDs: `investorStructure` = savings, fdr, both; `loanMode` = auto or manual; `savAmount`, `fdrAmount`, `bankLoanAmount` derived total. FDR and Savings each own start, tenure, confirmation/receipt/access controls and timeline.
- Manual: effective selected amounts S and F; total P = S + F. Savings-only hides/disables FDR inputs and excludes hidden FDR values and warnings; converse for FDR-only. Both shows both separate panels.
- Auto: candidate P sizes the proof target after own cost reserves: `ceil(max(0,target-max(0,qualOwn-actualOwnDepositReserve-selectedOtherReserve-max(0,bankUpfront(P)-rawPaidBank))))` (rounding epsilon 1e−7). Iteration is bounded by ceil(target), starts at 0 and checks fixed points; cycle/nonconvergence falls back to cap with explicit warning. Savings/FDR/Both allocation is unchanged. Invalid savings <500k or >10m is excluded from eligible funds and its cost estimate; a discontinuous estimate can trigger the conservative warning. Manual mode uses entered products. Auto does not allocate investor funds to reserve, fees or tuition. Actual eligible support can still fall short due to product access/receipt/dates.
- Signed funding agreement, valid start, positive integer contractual months, and selected access gate study projections. Unknown access can be conditional projection (never current); by-intake access allows projection; termEnd access requires contract end on/before relevant evaluation date. Current support additionally requires receipt confirmation, access not unknown, and eligible as of now. New profiles do not assume money received.
- Target qualifying investor requires eligibility and holding maturity by cutoff; available study projection and receipt-confirmed current amounts remain distinct. Product terms verification flags generate warnings; not evidence of actual bank approval.
- No repayment schedule, investor return-loan amount, repayment-adjusted annual income, or repayment-specific document requirement belongs in this application; repayment is a separate tool. Retain funding agreement/access checks. Distinguish bank/FDR maturity refund from investor principal repayment. A legacy static wording referring to separate repayment assessment is not a repayment calculation.

## BR-05 — Savings cost and FDR deposit/profit (03B/04)

- Savings (current Pubali planning assumptions): valid S × 13% × months/12, rounded to nearest BDT as advance nonrefundable margin/interest. Duty each by valid S: ≤400k 0; ≤500k 150; ≤1m 500; ≤5m 3,000; otherwise 5,000 BDT. Two accounts, duty ×2; upfront = margin + duty. These are model assumptions, not current verified bank charges.
- FDR margin = F × margin%; service = F × charge% (principal-based); net deposit = max(0, margin − service).
- Profit basis selectable: gross margin or net deposit. Profit = selected base × yearly profit rate × months/12 × (1 − min(100%, tax rate)). Estimated maturity = net deposit + after-tax profit.
- Upfront FDR = service + max(0, margin − service) = max(margin, service). Normally service is part of margin; warn if service exceeds margin. The same single `ownBankCosts` helper is used in sizing, upfront reserve and reported bank cost. Default new assumptions 10% margin, 2% service, 8.5% yearly profit, 10% tax, gross basis; user must confirm bank terms.
- Product funding amount and upfront/returnable bank deposit are different figures.

## BR-06 — Costs to arrival and possible visa-refusal refund (04)

- Arrival model includes application fee, planned tuition deposit, permit fee, biometrics (CAD converted), VFS, medical, documentation, airfare (BDT), optional other unlisted expenses, FDR service charge, Savings margin/duty, and net refundable FDR deposit. For normal FDR service ≤ margin, service + net deposit = margin; do not double count service.
- Possible tuition refund = max(0, planned tuition deposit − refusal deduction) × FX. Model adds net FDR deposit to possible refund. This assumes planned payments were actually made and applicable refund conditions; it is not a promise.
- Other arrival expenses (application, visa, biometrics, VFS, medical, documentation, airfare, optional unlisted) are always estimates in overall arrival outlay. The new checkbox `includeOtherArrivalCosts` defaults false on new/legacy profiles. Only if ticked, `selectedOtherReserve = max(0, fixedOther − min(arrivalAlreadyPaidBDT,fixedOther))`; otherwise zero, and the optional-paid input is disabled/ignored. Separately arranged or not yet confirmed expenses never reduce listed own funds. Unchecked plus `arrivalBudgetConfirmed` confirms separate arrangements; unchecked without confirmation is a warning and not readiness. Changing selection clears confirmation.
- Bank upfront is mandatory own-funded: `paidBank = min(bankAlreadyPaidBDT,bankUpfront)`, `bankReserve = bankUpfront − paidBank`. `arrivalReserveBDT = bankReserve + selectedOtherReserve` is readonly. Independent paid-reflected amounts prevent optional costs from offsetting mandatory bank reserve; both cap/warn above their own estimate. Tuition timing remains separate. `otherCostTotal = fixedOther + bankUpfront` is an overall estimate, not own reserve. Old aggregated paid figures require reconciliation, never automatically classified.

## BR-07 — Allocation, academic shortfall and income (05–08)

- Same net tuition/living inputs as 01. Reserve remaining mandatory bank and selected other costs first and own deposit next (unless balance is after paid deposit); recognize planned deposit only to extent own-funded. Both A/B allocate own funds to all years’ tuition chronologically first, then living. Eligible investor support can pay living only. A/B still define their separate proof target. Unfunded deposit remains in year-one tuition. No negative balances or duplicated coverage.
- Per year: tuition shortfall + living shortfall = academic gap. Section 06 totals sum raw year-level gaps. Section 07 annual savings covers this same academic gap, not repayment of investor principal or hypothetical student earnings.
- Required constant annual net study savings = max over years (cumulative academic gap in BDT / years elapsed). Carry-forward each year: previous balance + annual net saving − that year's gap. Record first shortfall, worst negative balance; preserve signed negative values. This model assumes annual savings available in-year; not payment-day liquidity.
- Sponsor gross income total is aggregated across active sponsor income types. Salary taxable portion = salary − min(salary/3, 500,000); business full; rent 75%; interest full. Current model tax-free threshold BDT 400,000, or 450,000 for female/age ≥65. Above threshold, bands 300k at 10%, 400k at 15%, 500k at 20%, 2m at 25%, remainder 30%, minimum tax 5,000 when positive tax applies. Manual nonnegative household tax override replaces estimate. These are internal, unverified tax assumptions.
- Family cost = entered amount × selected period multiplier. Household net = gross − estimated/override tax − family expenditure; if supported children splitting enabled, divide by valid positive integer children count. Incomplete income/expenditure shows not assessed. Required gross uses a binary search maintaining entered income mix and applying taxes/family/child share; salary assumed if no gross entered. Monthly = annual/12.
- Own upfront need = arrivalReserve + ownDepositReserve; gap now/by intake = max(0, need − respective own current/projected amounts). Full own mandatory need = arrivalReserve + (totalT − currentDeposit) × FX + actualOwnDepositReserve; full gap = max(0, need − projected own). Total additional funds = full own gap + remaining living × FX. Academic, upfront, own mandatory and proof target gaps overlap; never add them indiscriminately. Section 07 income covers academic remaining tuition/living only; upfront gaps require separate timing plan. Overview and shared reports use these exact raw model values. Readiness requires own upfront gap by intake covered and reconciliation confirmed in addition to target/date checks.

## BR-08 — Student work (09)

Owner: `workResult()`, `drawWork()`, `workDefaults`.
- Province and editable wage, class hours/day & months, holiday hours/day & months. Current defaults MB CAD16.40/hour, 3×7 months, 8×5 months. Wage suggestions are planning data, not verified current minimum wages.
- Hours/month = hours/day ×30; totals = hours/month ×months; income = hours × hourly wage. Total class plus holiday, one table. No separate extra campus work model.
- All numeric inputs nonempty, finite, ≥0; daily hours ≤24; total months ≤12. Warn when class hours/day ×7 >24. Warning does not clamp arithmetic; actual work authorization must be verified separately.
- Prospective student earnings are informational only and are not credited to sponsor target or required income.

## BR-09 — FX, presentation, reports and checklist (10/settings)

- Use valid numeric BDT/CAD rate and metadata (manual, live, saved or fallback). Fallback 86.991 is historical estimate with explicit provenance, not a confirmed live rate. UI should show actual effective rate; failed update must not silently claim live.
- Student-specific checklist/document status persists with profile. Reports/checklist/instructions consume current consistent figures/statuses. CSV includes profile fields, summary, product timing, allocation/income. PDF uses standardized layout independent of screen theme, with checklist, instructions and combined modes; browser print separately controlled.
- Three current themes: Classic Ivory, Sage & Teal, Graphite & Copper. Screen highlight colors respectively `#F4EEDD`, `#D4E9DB`, `#EBD9CE`; good/warning/error remain semantically distinct. Device theme is not student data. Legacy glacier migrates to graphite.
- Mobile optimized dashboard/accordion uses shared form DOM, not new calculation model. Calculator keyboard and mouse operations must be modal-scoped and not change main form. Short screen-only animations, read-only contextual field guidance and save/export notifications implemented. No private counselor-note storage added. r3 optional-arrival expense choice supersedes compulsory reservation of other costs; own tuition and mandatory bank rules remain approved; unrelated financial rates, holding dates, taxes and work rules remain unchanged.

See [impact index](StudyPermit_HTML5_Change_Impact_Index.md) for ownership routes and [regression specification](Regression_Test_Cases.md) for invariants.

### r3 example: 2027-01-02 approved clarification
Internal target 96,896 CAD at 87.085 BDT/CAD = 8,438,188.16 BDT; 2,300,000 own listed, FDR-only auto with 10% margin, service within margin, no paid deposit/bank amount. Default unchecked: no other reserve; investor principal 6,820,210 BDT, bank upfront 682,021 BDT. Tick Yes: 136,464.975 BDT other expense reserve; investor principal 6,971,837 BDT. Both are proofs-of-funds planning calculations, not verified bank approvals.

### r4 configuration-only release
GitHub public identity defaults change the Settings form only; all r3 tuition, bank, optional-cost, funding, timeline, income and output rules remain unchanged.
