# Automated browser regression

Run from repository root with Python 3.10+ in an isolated local environment. The application remains one self-contained HTML; these dependencies are test-only.

```sh
python -m pip install -r tests/requirements.txt
python -m playwright install chromium
python tests/regression.py --app index.html
```

If Chromium is already installed, use `--browser /path/to/chromium`. Optional `--baseline /path/to/verified_previous.html` additionally compares entire model, display/serialized state and PDF text/page pixels and CSV byte equality to the verified r3 HTML. Use the r3 historical hash in the changelog. Default output is ignored `qa_results/`; it contains synthetic PDF/CSV/JSON files and screenshots. Never commit actual student exports or credentials.

The runner serves a temporary local copy, freezes the assessment date, uses synthetic records, blocks real external network traffic, and mocks GitHub student snapshot requests. It exits nonzero when an assertion fails. This release's [latest_results.json](latest_results.json) records executed checks against the exact current app SHA-256. A future checkout must be tested anew. A fresh run without `--baseline` omits baseline-only comparisons.

Current coverage includes exact financial/date fixtures, product gating, own-only deposit/tuition and bank reserve, explicit opt-in vs separate expense reserve, dual paid-cost controls and exact additional-funding oracle, legacy migration, six viewport widths and three themes, mobile/help/calculator keyboard, reduced motion, actual saved PDF/CSV/JSON parsing, print invocation and Chromium print PDF, profile switch/duplicate/reload & import, quota/corrupt storage, mocked GitHub manual/idle auto-save/load/partial failure, default identity and explicit activation with remembered token. Real student-profile GitHub API, user OS download policies, physical Android/iPhone and Safari remain separate acceptance checks.

See [Regression Test Cases](../docs/Regression_Test_Cases.md) for the complete manual/automation acceptance specification and [Verification](../docs/StudyPermit_HTML5_Verification.md) for historical and current evidence. Do not claim unexecuted coverage as PASS.
