# Regression Test Cases — repeatable release acceptance

Target: `index.html`, SHA-256 `2368A658C59621C6F543DF86226060BE1E37FDC89F60F02F34D2BFBB9EB9D5E6`.

This is the **manual/automation acceptance specification**; the current executable suite is [tests/regression.py](../tests/regression.py) and the current run records 231 passes, zero failures in [latest_results.json](../tests/latest_results.json). For every future patch do not assume previous cases pass; record fresh evidence. The runner covers a representative subset plus UX and storage checks. See [historical verification](StudyPermit_HTML5_Verification.md) for actual past results. Preserve prior evidence; record fresh evidence against the exact candidate hash. Run critical scope-specific tests plus smoke tests across unaffected areas.

## Environment and test procedure

- Use a clean, isolated browser profile with synthetic data, no real GitHub credentials, and a deterministic local HTTP origin. Do not clear the user's browser data. Freeze the local assessment date at **2026-12-28** for Fixture A; calculate date-dependent expectations anew for another day. Test offline and simulated API errors; use a permitted sandbox only for optional real remote tests.
- Baseline first, candidate second; same fixture/clock/origin/settings. Save raw `window.__calculation`, `window.__tuition`, `window.__R` and `collectAssessment()`, ignoring only nondeterministic timestamps/account IDs when justified. In browser tools, input genuine typing/change events; trigger dynamic rendering; wait for persistence. Compare raw numeric values to ≤0.01 BDT/CAD tolerance and exact strings/statuses when meaningful; monetary display can round.
- Test viewports 320, 360, 390, 430, 760, 1024, 1280 and 1440 px, mobile portrait and landscape where practical. Test at browser zoom and keyboard-only. Browser console must contain no attributable runtime exceptions; table overflow must be contained rather than whole-document overflow.
- Evidence: exact hash, browser/OS, viewport, theme, fixture, date, steps, expected/actual, PASS/FAIL/NOT RUN, screenshot or artifact when safe. Count each executed case once. No personal information in screenshots.
- Source static checks: preserve 208 original app IDs/order plus 3 identified head nodes and ten script boundaries on nonstructural changes, no duplicate IDs, valid anchors, HTML5 standards mode, no edited vendor block; for new approved IDs, document additions. On CSS-only patches compare script blocks byte-identically; check layout without modifying state/model.

## Fixture A — synthetic deterministic 4-year assessment

| Input | Value |
|---|---|
| Date | 2026-12-28 |
| Student / institution / program | Test Subject / University of Manitoba / Bachelor of Engineering in Civil Engineering (synthetic sample labels) |
| Duration | 4 years |
| Class start | 2027-09-01 |
| Annual tuition / scholarship | CAD 27,000; first-year CAD 1,000 |
| Annual living cost | CAD 23,448 |
| FX | Manual 86.991 BDT/CAD |
| Method / deposit | Method B; own, plannedOwn, CAD 10,000 |
| Own funds / arrival reserve | 1 sponsor; savings BDT 2,700,000, opened 2026-12-27; savings target 2,300,000; automatic reserve; other expense checkbox explicitly checked for this historical comparison fixture; paid-bank 0; paid-other 0; extra unlisted 0 |
| Investor structure | Both; manual; savings BDT 2,000,000; FDR BDT 3,000,000 |
| Product dates | Both 2026-12-01, both 9 calendar months |
| FDR terms | 10%, charge 2%, gross basis, profit 8.5% yearly, tax 10% |
| Agreements/access | Signed funding agreement true; both byIntake; receipt false for both |
| Work estimate | MB, 16.40/hour, class 3h/day 7mo, holiday 8h/day 5mo |

Fixture A explicitly selects other expense reservation to retain the preceding opt-in comparison; real new profiles default unchecked. Leave other inputs at baseline defaults unless a case explicitly changes them; fee/support/tax verification flags are not assumed true for real applications. Set matching dates and amounts explicitly, not via legacy age-only inputs. Each independent test resets to Fixture A unless indicated.

### Exact numeric/date oracle (raw before formatting)

| Field/measure | Expected |
|---|---:|
| tuition array | [26000,27000,27000,27000] CAD |
| totalT / all living / totalCost | 107,000 / 93,792 / 200,792 CAD |
| Method B planned targetCAD / target | 99,896 CAD / 8,690,052.936 BDT |
| Method A planned targetCAD / target (A only) | 130,448 CAD / 11,347,801.968 BDT |
| Current deposit | 0 CAD |
| ownListed / ownForTarget / currentOwn | 2,700,000 / 2,062,557.115 / 2,062,557.115 BDT |
| own allocation after planned deposit | 1,192,647.115 BDT |
| Investor listed / projected / qualifying / current | 5,000,000 / 5,000,000 / 5,000,000 / 0 BDT |
| Target gap / current gap | 1,627,495.821 / 6,627,495.821 BDT |
| Auto Both target principal (includes cost reserve) | 6,808,329 BDT |
| Auto Both with 2,000,000 Savings | 4,808,329 FDR; total 6,808,329 BDT |
| FDR margin / service / net deposit | 300,000 / 60,000 / 240,000 BDT |
| FDR profit / estimated maturity | 17,212.5 / 257,212.5 BDT |
| Savings margin / duty / upfront | 195,000 / 6,000 / 201,000 BDT |
| 180-day product holding maturity | 2027-05-30 |
| Held / remaining holding days (each) | 27 / 153 |
| Contractual product maturity | 2027-09-01 |
| Sponsor holding maturity | 2027-06-25 |
| Visa / cutoff / latest opening | 2027-07-18 / 2027-06-28 / 2026-12-30 |
| Paid own CAD10k target (change only paid status) | 89,896 CAD / 7,820,142.936 BDT |
| PaidBefore own target balance | 1,192,647.115 BDT (other reserve and one 869,910 deduction) |
| Other arrival costs incl. bank upfront | 637,442.885 BDT |
| Full mandatory own funds required / additional gap | 9,945,479.885 / 7,245,479.885 BDT |
| Work hours class / holiday / total | 630 / 1,200 / 1,830 |
| Work gross annual income | CAD30,012 |

The oracle is independently derived from the implemented formulas; all numeric expectations should be checked in the live candidate. Other cases are relation-based, not hardcoded output snapshots.

## Finance, products and timing

| ID | Steps | Expected |
|---|---|---|
| F-01 | Fixture A then custom year tuition and both available 3- and 4-year durations | Tuition/living totals consistent with selected years; scholarship only first year |
| F-02 | Scholarship No, then > year-1 tuition | No award in No; capped award in Yes with warning |
| F-03 | Method B → A, then restore B | Exact target oracle; own spending order identical A/B |
| F-04 | PlannedOwn CAD10k; change planned amount | Target unchanged, allocation reserve updates; no money received assumption |
| F-05 | Switch paid then paidBefore own | Target decreases once; paid balance not deducted again; paidBefore adjusts listed balance once |
| F-06 | Legacy plannedSeparate and investor-paid import, unknown status | Migrate to own-only; require explicit review; preserve historical evidence; no duplicate reserve |
| F-07 | Both manual, change each amount separately | Total read-only sum; individual charges and timelines independent |
| F-08 | Savings-only after Both populated | All FDR fields hidden/disabled; FDR cost/eligibility/warnings excluded |
| F-09 | FDR-only after Both populated | Savings panel hidden/disabled; savings costs/eligibility/warnings excluded |
| F-10 | Auto Both and auto single product | Exact automatic fixture amounts; savings cap warning; derived fields read-only |
| F-11 | Savings 499,999; 500,000; 10,000,000; 10,000,001 | Invalid outside range not eligible; valid bounds counted subject to dates/agreement |
| F-12 | Savings and FDR separate tenure/start changes | Contractual and holding dates independently recomputed; charges change only for relevant product |
| F-13 | FDR rates, gross→net basis, charge > margin | Correct profit base and nonnegative net deposit; warning for excess charge |
| F-14 | Each access option; received toggle | Unknown only conditional, byIntake projection allowed, termEnd gate; current only when confirmed received and eligible |
| F-15 | Agreement false, missing start/term, future start | Exclude affected support; clear warning without blocking unrelated assessment |
| F-16 | 180-day cutoff boundary: before/on/after | Qualifying funds only through cutoff; holding vs contract clearly distinct |
| F-17 | Start Jan31; add one month, leap-year case | Calendar end-date clamp; 180 days remains independent |
| F-18 | Sponsor future start/missing date/one day old; add/remove account | Listed/current/matured/projected separated, stable account IDs, no hidden duplicate |
| F-19 | Two sponsors; toggle one/two and relationship | Only active sponsor included; no cross-profile leakage |
| F-20 | Other costs changed, paid reflected amount, negative and blank inputs | Reserves applied once, no negative allocations or misleading confirmation |
| F-21 | Other fees, FDR and savings costs, refusal deduction | Arrival total sums cost items including returnable deposit; possible refund capped at zero tuition part plus net FDR deposit; report matches |
| F-22 | FX manual, blank, invalid, success/failure mock, quick manual edit during refresh | Rate and provenance explicit; fallback not falsely live; newer manual change protected |
| F-23 | Method A/B with insufficient and excessive funds | Own tuition first, investor living only; allocation conservation; no negative need; excess not falsely spent |
| F-24 | Income absent, salary/business/rent/interest, monthly/annual, two sponsors | Correct annualization and separate tax calculations; incomplete state not assessed |
| F-25 | Tax override 0 / valid / blank / invalid; family period and split children | Correct override/estimate, income-share and required-gross solver |
| F-26 | Choose yearly gap with early heavier cost; carry-forward positive and negative | `needYear = max(cumulative gap / year)`; same `need` used in 06/07, signed carry-forward preserved |
| F-27 | Change student work wage/hours, exceed weekly warning, invalid daily or months | Fixture oracle, warning without clamping, invalid blank result, sponsor target and income unchanged |
| F-28 | Trigger no-income/full-coverage/shortfall condition | Overview numbers reconcile with 01–07; no independent formula, repayment not reintroduced |
| F-29 | Reconcile raw model to formatted output at display rounding | Differences limited to rounding/intentional distinct measures; no silent derivation from displayed values |

### Own-fund policy supplemental cases (r2, explicit opt-in fixture)

| ID | Scenario | Expected |
|---|---|---|
| F-30 | Own-funded deposit planned, actual paid before/after balance | Target unchanged until paid; own reserve exactly once; paid-after excludes already deducted payment |
| F-31 | Manual FDR 3m and valid savings 2m | All fee lines + FDR upfront once, reserve 637,442.885 BDT |
| F-32 | Insufficient own funds (200k) | Exact upfront gap; unused deposit remains tuition; no investor tuition coverage |
| F-33 | Plenty of own funds / A-B switch with manual product amounts | Full tuition first in both; investor only living; proof targets distinct |
| F-34 | Explicitly selected; unlisted 25k, optional paid 100k | Reserve 562,442.885; gap 7,170,479.885; cap optional paid independently; mandatory bank reserve retained |
| F-35 | FDR service charge > margin | Upfront max(service, margin); nonnegative refundable amount; flagged terms |
| F-36 | Auto FDR, Savings, Both | Cost-reserve-adjusted proof gap agrees with independent oracle; no cost funding by investor |
| F-37 | Legacy investor-paid/manual reserve | Archive old values; conservative status, review flag; no duplicate reserve |
| F-38 | Own mandatory gap and total gap | Raw same across overview, mobile, PDF checklist/guide/both and CSV; overlapping gaps not summed |
| F-39 | JSON/profile load and duplicate | Preserve new cost input/review fields; recalc readonly reserve; blank zeros own costs additions |
| F-40 | Nonconvergent auto sizing / invalid savings | Bounded conservative estimate warns; invalid product not eligible; manually reconcile terms |

### Optional other arrival expense cases (r3)

| ID | Scenario | Expected |
|---|---|---|
| F-41 | New profile defaults | Checkbox unchecked, optional reserve zero, bank reserve mandatory; unconfirmed source warning |
| F-42 | Fixture A unchecked, no other changes | Other estimate 136,442.885 BDT retained; bank reserve 501,000 BDT, own gap 7,109,037 BDT |
| F-43 | Check reconciliation when source checkbox off | Separate funding confirmed; no optional deduction |
| F-44 | Toggle on/off after confirming | Reset reconciliation flag; recompute optional reserve and auto sizing immediately |
| F-45 | Bank paid 50k and selected optional paid 100k | Independent reserves 451,000 and 36,442.885; unchecked optional paid cannot offset bank |
| F-46 | Excess bank/optional paid | Cap independently at corresponding totals; warning |
| F-47 | 96,896 CAD target, FX 87.085, own 23 lakh, FDR-only auto, 10% upfront | Default 6,820,210 BDT; checked 6,971,837 BDT; uncheck restores original; given bank already paid 100k, independently solve cost-adjusted gap |
| F-48 | Load r2 legacy combined paid values | Default unchecked, reset old reconciliation, archive aggregate paid for manual classification; no silent offset |
| F-49 | PDF/CSV opt-in vs separately arranged; JSON reload | Choice and estimates visible, reserve and own gap exactly match raw model; persisted fields and derived reserve restored |
| F-50 | Mobile question and control | Wide full-column label readable, choice toggles same shared calculations, no extra profile-specific inputs outside shared DOM |

## UI, accessibility, theme and mobile

| ID | Steps | Expected |
|---|---|---|
| U-01 | Open every desktop sidebar section, settings, direct section hash | Correct panel/anchor and active navigation; no orphan section |
| U-02 | Mobile dashboard open each accordion and nested 03A/B/C; back/collapse | Only intended panel open; bottom close works; values retained |
| U-03 | Resize desktop→mobile→desktop while editing | Shared inputs/state; desktop restored; no duplicated IDs |
| U-04 | Sweep widths listed above; long labels, BDT words, wide tables | No whole-page horizontal overflow; local table scroll/hints, buttons reachable |
| U-05 | Switch all 3 themes, reload | Palette and neutral row/KPI/read-only tint match theme; good/warn/bad remain distinct; persisted selection |
| U-06 | Seed former `glacier` preference | Graphite & Copper selected; valid store key; same profile |
| U-07 | Compare raw assessment/model and print across all themes | Screen-only differences; state/model/standard print/PDF invariant |
| U-08 | Open calculator; keyboard digits, operators, parentheses, decimal, Enter, Backspace, Escape and mouse | Same arithmetic, scoped keys, main form unaffected; Escape closes |
| U-09 | Date calculator known dates including leap date and invalid input | Correct difference, no crash; close and return to form |
| U-10 | Keyboard tab navigation, dialogs, select, forms, touch buttons | Labels/focus visible, no unreachable controls/interference |

## Profiles, persistence and security

| ID | Steps | Expected |
|---|---|---|
| S-01 | New draft, save/add with synthetic name, duplicate, switch | Distinct IDs; duplicate preserves selected financial details but clears doc statuses; no cross-student leakage |
| S-02 | Edit a profile, wait >500ms, reload same origin | Local current profile retained; dirty state accurate; remote status not claimed |
| S-03 | Reset confirm/cancel; switch profiles | Cancel unchanged; reset selected profile only, local until remote save/auto-sync |
| S-04 | Export one JSON and master; parse/import into isolated profile | Schema and key fields retained; master merges, absent profiles unchanged; draft exclusion understood |
| S-05 | Import legacy missing product fields and current historical paid status | Legacy amount split/access/receipt mapping, paid status retained; no repayment doc keys |
| S-06 | Invalid JSON, wrong format, canceled import | Error or no-op; compare existing profiles before/after; report any partial change as defect |
| S-07 | Mock GitHub configuration/read/PUT/403/401/404/network loss | Honest status, no production request; no false success; local data recoverable |
| S-08 | Mock manual save, trusted edit auto-save, same-second collision, load conflict | Student snapshot paths unique, master on manual save, local dirty data protected on non-forced load; deliberate forced-load confirmation |
| S-09 | Mock delete/cancel/multiple profiles and partial error | Only selected profiles affected; no undesired remote deletes; error after partial operations documented |
| S-10 | Remember token off/on and off + save settings; search exports | Token not in exported profile JSON; local storage only when opted in; use fake token only |
| S-11 | Browser storage disabled/full, different origin, local vs remote mismatch | Do not claim sync; show persistent local storage warning and no false success; preserve unreadable original bytes; recover using safe backup |
| S-12 | Checklist item status change, same profile reload/import, duplicate | Status retained for correct profile/keys; duplicate cleared; PDFs and CSV reflect relevant state |

## Real export acceptance (critical)

| ID | Operation | Must verify |
|---|---|---|
| E-01 | Checklist PDF | Actual saved PDF opens, A4 pages, checklist statuses, correct case/filename, no clipped tables |
| E-02 | Instructions PDF | Actual saved file opens, all instructions and financial context, headers/footers/page integrity |
| E-03 | Both PDF | Actual saved file opens, both content sets, page breaks and no lost/duplicated substantive rows |
| E-04 | CSV | Actual saved file is UTF-8 with BOM, parsable CSV; fields/quotes/commas/newlines preserved; product raw/summary/status values match |
| E-05 | Single profile JSON | Actual file opens/parses; schema/version and identity/data round trip without cross-profile changes |
| E-06 | Master JSON | All intended real student profiles, no draft/token, correct schema; isolated import merge test |
| E-07 | Browser print | Print selection dialogs, desktop/mobile collapsed cards available, expected content/preview, actual Save to PDF if selected |
| E-08 | Screen theme × PDF/CSV | Same fixture and clock: PDF extracted text and rendered pages unchanged; CSV bytes same excluding intentional varying metadata |
| E-09 | Download blocked, canceled, repeated and long names | Accurate status, retry/open path where provided; no claim OS save succeeded if canceled |

Record generation, browser download initiation, OS file presence/nonzero size, successful open/parse and content comparison independently. If possible use automated downloads with saved paths plus PDF parser/render review and CSV/JSON parser. Historical audits generated valid bytes and observed download events, but the OS save was canceled; these specific acceptance checks still need a real browser/save path.

## Run log template

| Case | Candidate SHA | Browser/viewport | Actual/evidence | Result |
|---|---|---|---|---|
| [ID] | [SHA] | [environment] | [observed result / artifact] | PASS / FAIL / NOT RUN |

Critical release blockers: wrong target/shortfall, current vs projected misstatement, state loss or cross-profile leak, data corruption, false save/export claim, inaccessible primary workflow, or unintended dependency change. Resolve or obtain informed explicit exception. Separately record physical mobile/Safari, actual download confirmation and authorized live GitHub round-trip as open until done.

## UX release supplemental automated cases
- Help: open the correct help text with click/touch, Esc/close restores focus, direct BDT amount label and amount-in-words continue refreshing. No extra profile fields.
- Motion: no animation with reduced-motion; display-only state unchanged across theme and mobile viewport. Help/notices hidden in print.
- Save: local-only explicit; remote complete / partial master failure / remote failed distinct; quota failure visible and corrupt local storage never overwritten.
- Export: generate and save actual PDFs, CSV, JSON; parse and compare to baseline; simulate Blob URL failure, confirm truthful error. Print selector and Chromium print PDF separate from ordinary OS print.

### r4 GitHub identity cases (I-61)
- Fresh page: owner/repo/main populated, token blank; no GitHub network calls. Defaults not serialized as assessment fields.
- Remembered token: displayed, no remote calls or auto-sync until explicit Save settings; local save remains local.
- Save settings: default destination works with mock; alternate owner/repo remain editable for the tab. Remote snapshots never include token. Reload prefilled identity and remembered token; require explicit activation again.
- Compare entire raw model, display data, serialized assessment, PDF text/pixels and CSV bytes with verified r3 source.
