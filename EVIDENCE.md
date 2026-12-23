 Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 
'c3c986b951b2bd5c6ca45561308688aa32da7756'

- Reused lab files, tests and examples: 
reused lab files: 'calculator.py', 'test_calculator.py', 'README.md', 'REQUIREMENTS.md', 'run.sh', 'check.sh.' which come from previous labs; new files: 'batch_runner.py', 'batch_calculator.py', 'data/' and 'EVIDENCE.md']

- Feature branch and PR: 
coursework-branch, https://github.com/ababiyansebastin/Calculator/tree/coursework-branch and saved PR in file]

- Self-review: [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: 
r2: test_batch_calculator.py: divide by zero returns error

- Expected result and actual failure: 
result expected: "divide", "8", "0" = "ERROR", "", "DIVISION_BY_ZERO" | actual result: 'NotImplementedError: complete process_calculation for the coursework'

- Before/fix commits: 
before fix commit: '79a35d62c3ec41ec39ebe207911da43b1aca4508' | fix commit: '38bc66d97fb10890877e18ae106ef3350e64a3ae'

- Failing/passing local runs: 
failed: ran: 'python3 -m pytest -v > evidence/local-before.txt 2>&1' (failed once: saved in evidence/local-before.txt')
passing: ran: 'python3 -m pytest -v > evidence/local-after.txt 2>&1 (passing: saved in evidence/local-after.txt)

- Failing/passing CI runs: 
failed CI run: https://github.com/ababiyansebastin/Calculator/actions/runs/51047115278, 79a35d6, /home/babiyans/h-drive/Calculator/evidence/ci division by zero failure .png
passing CI run: https://github.com/ababiyansebastin/Calculator/actions/runs/51071652190, 38bc66d, /home/babiyans/h-drive/Calculator/evidence/CI division by zero success .png

- CI diagnosis: 
event: 'push' | runner: 'ubuntu-latest' | job: 'tests' | failed step: 'run step' | log message: 'FAILED test_batch_calculator.py::test_divide_by_zero_returns_error - NotImplementedError: complete process_calculation for the coursework'

- Cause and implementation fix: the divison by zero was not implemented in the batch_calculator.py, only the test_batch_calculator.py and so the test was not executable.

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: 
native: ran:'python3 batch_runner.py data/normal.csv evidence/normal-results.csv' and output saved to 'evidence/normal-results.csv'
mixed: ran: 'python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv'

- Container build/run commands and image tag: [README reference or commands]

- Input/output transfer: [how files enter and leave the container]

- Mixed-run interpretation: 
Processed 8 records: 4 succeeded, 4 failed 
Failed:
Record 2: DIVISION_BY_ZERO
Record 4: UNKNOWN_OPERATION
Record 5: INVALID_NUMBER
Record 8: INVALID_NUMBER


- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
