 Coursework evidence

## 1. Starting point and Git review

- Starting commit: 
'c3c986b951b2bd5c6ca45561308688aa32da7756'

- Reused lab files, tests and examples: 
reused lab files: 'calculator.py', 'test_calculator.py', 'README.md', 'REQUIREMENTS.md', 'run.sh', 'check.sh.' which come from previous labs; new files: 'batch_runner.py', 'batch_calculator.py', 'data/' and 'EVIDENCE.md']

- Feature branch and PR: 
coursework-branch, https://github.com/ababiyansebastin/Calculator/tree/coursework-branch and https://github.com/ababiyansebastin/Calculator/pull/7/changes/1052a6c640477f3e87a1e52fd27b260693772ec6 (evidence/PR coursework-branch to main.png)

- Self-review: 40 files changed, 883 insertions(+), 11 deletions(-), created test_batch_calculator.py and edited batch_calculator.py to fullfill the requirements of the courework brief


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
failed CI run: https://github.com/ababiyansebastin/Calculator/actions/runs/51047115278, 79a35d6, evidence/ci division by zero failure .png
passing CI run: https://github.com/ababiyansebastin/Calculator/actions/runs/51071652190, 38bc66d, evidence/CI division by zero success .png

- CI diagnosis: 
event: 'push' | runner: 'ubuntu-latest' | job: 'tests' | failed step: 'run step' | log message: 'FAILED test_batch_calculator.py::test_divide_by_zero_returns_error - NotImplementedError: complete process_calculation for the coursework'

- Cause and implementation fix: the divison by zero was not implemented in the batch_calculator.py, only the test_batch_calculator.py and so the test was not executable as it caused a NotImplementedError byt the process_calculation.

## 3. Repeatable checks and local hook

- Common check script: 

chmod +x check.sh
./check.sh

- Prerequisites and hook installation: 

- # Acknowledgements (my README.md)
  resused lab material: 'calculator.py', the test 'test_calculator.py', documents including the 'README.md' and REQUIREMENTS.md' and 'run.sh' and 'check.sh'
- #prerequisits (my README.md)
  activate pytest environment: source /opt/python-venv/sccm-4910/bin/activate

  run the check.sh through the terminal - type:
  chmod +x check.sh
  ./check.sh

  install the hook through the terminal everytime you clone - type:
  chmod +x check.sh hooks/pre-commit
  cp hooks/pre-commit .git/hooks/pre-commit
  chmod +x .git/hooks/pre-commit

- Blocked commit attempt: 
before block commit: 
'be318237f1fc679b53f477468c4e0d98eac801c0' | git status -s: m batch_calculator.py
after block commit: 
FAILED test_batch_calculator.py::test_invalid_number_cases - AssertionError: assert ('ERROR', '', 'WRONG_NUMBER') == ('ERROR', '',...VAL...
FAILED test_batch_calculator.py::test_error_priority_order - AssertionError: assert ('ERROR', '', 'WRONG_NUMBER') == ('ERROR', '',...VAL...


- Permitted commit after the fix: 54e573cbaab68189a36b763c40998bc5097ff4e6
QUALITY GATE PASSED
[coursework-branch 54e573c]

- Hook limitations and independent CI checks:
it gives early feedback by catching any failures on the terminal before the commit is saved but they can be deleted, and everytime the repository is cloned, you'll have to install the hook. 
the CI check makes sure the check script that is run is being run every-time without it being skipped.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: 
native: ran:'python3 batch_runner.py data/normal.csv evidence/normal-results.csv' and output saved to 'evidence/normal-results.csv'
mixed: ran: 'python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv'

- Container build/run commands and image tag: built image 'calculator-batch:1.0' using:
for normal.csv : 'docker run --rm -v "$(pwd)/data:/app/data:z" -v "$(pwd)/evidence:/app/evidence:z" localhost/calculator-batch:1.0 data/normal.csv evidence/docker-normal-results.csv'
for mixed.csv : 'docker run --rm -v "$(pwd)/data:/app/data:z" -v "$(pwd)/evidence:/app/evidence:z" localhost/calculator-batch:1.0 data/mixed.csv evidence/docker-mixed-results.csv'

- Input/output transfer: 
enters the data folder to recieve the input: '-v "$(pwd)/data:/app/data:z"'
output then put into the evidence folder: '-v "$(pwd)/evidence:/app/evidence:z"' 

- Mixed-run interpretation: 
Processed 8 records: 4 succeeded, 4 failed 
Failed:
Record 2: DIVISION_BY_ZERO
Record 4: UNKNOWN_OPERATION
Record 5: INVALID_NUMBER
Record 8: INVALID_NUMBER


- Python version and Docker environment: 
docker environment: podman version 4.9.3
python version: container image - python:3.11-slim | host python - python 3.12.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: 
9f6515f0cc275429af82d118e093abce0255a96b
https://github.com/ababiyansebastin/Calculator/actions/runs/51336186124
- Test gate, image build and smoke-test outcomes: test gate - bash check.sh which passes all the 16 tests, image built: calculator-batch:1.0
- Smoke fixture and expected-output check: no committed CI smoke fixture or automated CSV comparison script added to 'ci.yml'


## 6. Reproduction notes

- Checkout tested during development: 9f6515f0cc275429af82d118e093abce0255a96b
- Documented setup and commands tried: followed the prerequisites of implementing the 'hook' and 'check.sh' and the 'dockerfile' inside a fresh clone
- Outcome and any limitations: All 16 test passed the 'QUALITY GATE PASSED' and data/normal.csv gave a result of 6/6 passed, the hook isn't automatically enabled and you also have to activate pytest upon accessing a fresh repo.



