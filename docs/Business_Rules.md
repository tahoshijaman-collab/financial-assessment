# Business Rules — current implemented planning model

Source: `index.html` · SHA-256 `3EAD152309645C3E9C8417267E3FA134F8A9360E09C53313C0934164BDAB3ED1`.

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
- New profiles start with tuition deposit source own and `plannedOwn`; planned payment remains in target until actually paid. Unpaid amount can be reserved/allocated only to the extent funded. A listed balance before own payment (`paidBefore`) must be adjusted for the actual deposit once; an already adjusted balance must not be deducted again. `plannedSeparate` represents separate funds; unknown timing is conditional.
- Sponsor reserve for own planned/unknown/before-payment deposit affects projected study allocation, not current target basis unless actually paid. Arrival reserve is deducted from own available funds according to the model. Investor-funded already-paid deposit contributes to auto principal requirement and is deducted from matching usable support so it is not double counted. Investor-funded unpaid deposit is already included in target.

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
- Auto: qualified own target-basis funds are subtracted from target; gap = max(0, target − ownForTarget). Total = ceil(gap + already-paid investor-funded deposit − 1e−7). Savings-only takes entire total; FDR-only takes entire total; Both takes min(requested savings, total) and assigns residual to FDR. Combined total read-only; automatic fields read-only as appropriate. Requested Savings outside cap is warned. Savings principal outside supported BDT 500,000–10,000,000 is excluded from eligible support; listed requested amount remains visible.
- Signed funding agreement, valid start, positive integer contractual months, and selected access gate study projections. Unknown access can be conditional projection (never current); by-intake access allows projection; termEnd access requires contract end on/before relevant evaluation date. Current support additionally requires receipt confirmation, access not unknown, and eligible as of now. New profiles do not assume money received.
- Target qualifying investor requires eligibility and holding maturity by cutoff; available study projection and receipt-confirmed current amounts remain distinct. Product terms verification flags generate warnings; not evidence of actual bank approval.
- No repayment schedule, investor return-loan amount, repayment-adjusted annual income, or repayment-specific document requirement belongs in this application; repayment is a separate tool. Retain funding agreement/access checks. Distinguish bank/FDR maturity refund from investor principal repayment. A legacy static wording referring to separate repayment assessment is not a repayment calculation.

## BR-05 — Savings cost and FDR deposit/profit (03B/04)

- Savings (current Pubali planning assumptions): valid S × 13% × months/12, rounded to nearest BDT as advance nonrefundable margin/interest. Duty each by valid S: ≤400k 0; ≤500k 150; ≤1m 500; ≤5m 3,000; otherwise 5,000 BDT. Two accounts, duty ×2; upfront = margin + duty. These are model assumptions, not current verified bank charges.
- FDR margin = F × margin%; service = F × charge% (principal-based); net deposit = max(0, margin − service).
- Profit basis selectable: gross margin or net deposit. Profit = selected base × yearly profit rate × months/12 × (1 − min(100%, tax rate)). Estimated maturity = net deposit + after-tax profit.
- Upfront FDR = margin; service is part of margin, not a second charge atop it. Warn if service exceeds margin. Default new assumptions 10% margin, 2% service, 8.5% yearly profit, 10% tax, gross basis; user must confirm bank terms.
- Product funding amount and upfront/returnable bank deposit are different figures.

## BR-06 — Costs to arrival and possible visa-refusal refund (04)

- Arrival model includes application fee, planned tuition deposit, permit fee, biometrics (CAD converted), VFS, medical, documentation, airfare (BDT), FDR service charge, Savings margin/duty, and net refundable FDR deposit. For normal FDR service ≤ margin, service + net deposit = margin; do not double count service.
- Possible tuition refund = max(0, planned tuition deposit − refusal deduction) × FX. Model adds net FDR deposit to possible refund. This assumes planned payments were actually made and applicable refund conditions; it is not a promise.
- Arrival reserve is a separate source-of-funds adjustment; do not reduce the target for merely planned tuition. There must be explicit confirmation of payable costs, funding and fee assumptions.

## BR-07 — Allocation, academic shortfall and income (05–08)

- Use the same net tuition and living inputs as 01. Recognize deposit in allocation only as paid or funded plan. Apply own eligible projected study funds before investor support for each bucket. Method A allocates all years' tuition first, then all living; B allocates tuition then living chronologically by year. Unused balance persists to later buckets; no negative allocation.
- Per year: tuition shortfall + living shortfall = academic gap. Section 06 totals sum raw year-level gaps. Section 07 annual savings covers this same academic gap, not repayment of investor principal or hypothetical student earnings.
- Required constant annual net study savings = max over years (cumulative academic gap in BDT / years elapsed). Carry-forward each year: previous balance + annual net saving − that year's gap. Record first shortfall, worst negative balance; preserve signed negative values. This model assumes annual savings available in-year; not payment-day liquidity.
- Sponsor gross income total is aggregated across active sponsor income types. Salary taxable portion = salary − min(salary/3, 500,000); business full; rent 75%; interest full. Current model tax-free threshold BDT 400,000, or 450,000 for female/age ≥65. Above threshold, bands 300k at 10%, 400k at 15%, 500k at 20%, 2m at 25%, remainder 30%, minimum tax 5,000 when positive tax applies. Manual nonnegative household tax override replaces estimate. These are internal, unverified tax assumptions.
- Family cost = entered amount × selected period multiplier. Household net = gross − estimated/override tax − family expenditure; if supported children splitting enabled, divide by valid positive integer children count. Incomplete income/expenditure shows not assessed. Required gross uses a binary search maintaining entered income mix and applying taxes/family/child share; salary assumed if no gross entered. Monthly = annual/12.
- Overview uses same raw totals, target, actual/required income, projected academic coverage, arrival and possible refund. It is a summary, not another financial engine.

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
- Mobile optimized dashboard/accordion uses shared form DOM, not new calculation model. Calculator keyboard and mouse operations must be modal-scoped and not change main form. Short screen-only animations, read-only contextual field guidance and save/export notifications implemented. No private counselor-note storage or export fields added. All financial rules unchanged.

See [impact index](StudyPermit_HTML5_Change_Impact_Index.md) for ownership routes and [regression specification](Regression_Test_Cases.md) for invariants.
