# Coursework evidence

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

- Starting commit: 64837a0e0140198072c264f8bbe88bbb6d4c5ef3
- Reused lab files, tests and examples: calculator.py / test_calculator.py / run.sh / check.sh
- Feature branch and PR: 
branch: coursework
Title: Coursework 
PR #4 
URL: https://github.com/samtolkien/calculator/pull/4
Evidence: 
evidence/pr-changes-batchCalc.png 
evidence/pr-changes-ci.png 
evidence/pr-changes-hook.png 
evidence/pr-changes-testCalc.png 
evidence/pr-overview.png 
evidence/pr-review-complete.png
- Self-review:
I have reviewed all 25 changed files, I checked my implementation and assessed whether my code meets the coursework's requirements, I did not find any issues apart from one spelling
mistake in EVIDENCE.md which I have corrected since. No unrelated files were included. Key aspects that I checked were my self made tests, GitHub actions workflow and pre-commit hook.


## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R5, test_processCalculation in test_calculator.py
- Expected result and actual failure: Expected result - ("OK", 5, "") Actual - NotImplementedError because the function still contains this placeholder
- Before/fix commits: Before: 19a8a362c62115513c182b8285bd96b3d8b4d744 Fix: 655727322db40029b0aebc63809a152d795029dc 
- Failing/passing local runs: 
Failing:
Command:  python -m pytest -v 
Outcome:  1 failed, 6 passed
Saved log path: evidence/local-before.txt 
Screenshot: evidence/failing_batch_test.png

Passing:
Command:  python -m pytest -v
Outcome:  7 passed
Saved log path: evidence/local-after.txt
 
- Failing/passing CI runs: 
Failing:
URL: https://github.com/samtolkien/calculator/actions/runs/49396330044/job/152033819661 
Outcome: 1 failed 6 passed, 
Saved files: evidence/ci_before.png and evidence/ci-before.txt

Passing:
URL: https://github.com/samtolkien/calculator/actions/runs/49835620255/job/153555139059
Outcome: 7 passed
Saved files: evidence/ci_after.png
- CI diagnosis: 
Event: Push to coursework branch 
Runner: ubuntu-latest (Python 3.11.18) 
Job: test 
Failed step: Run python -m pytest -v 
Log message: NotImplementedError: Complete process_calculation for the coursework
Result: 1 failed, 6 passed Exit Code 1
Evidence: evidence/ci_before.png
- Cause and implementation fix: Originally failed because the function had not been worked on at all
The implemented error priority is: UNKNOWN_OPERATION -> INVALID_NUMBER -> DIVISION_BY_ZERO
I used float() to convert the strings to numerical values
What changed in batch_calculator was I added strip functions to remove surrounding whitespace, I used several if statements and try/except to validate inputs, this was to make sure 
the operations only consisted of one of four supported operations this is the most important error. Next in importance, I checked whether the a_text and b_text were valid, so only 
numerical values.
I then used if statements to ensure there was no division by 0 which carries third most importance, so when the operation was divide I checked whether the b_text is 0. 
Following validation, I used if statements for when each of the four operations are inputted, and their respective function would be called, with parameters of the 
a_text and b_text. A variable 'result' is used to store the result of each function called. This value is then returned with the tuple ("OK", result, "") as long as there
are no errors.
I then added to the test_calculator with assertions to check whether each part of the batch calculator was working as expected and returned the correct tuples, this consisted of 
checking each operation function, whether the surrounding  whitespace is removed successfully and still provide the correct results. Further, it checked whether the calculator 
successfully supports negative values and contain a negative value in the result. It also checked whether the program responds correctly to invalid numbers such as a word instead of 
a number, whether the program responds correctly to a division by zero, and can it handle decimal inputs and outputs. It also checked the response to unknown operations and whether 
the calculator responds with the correct error first as each error has its own rank of importance. So testing overlapping errors confirmed this priority level of errors.

## 3. Repeatable checks and local hook

- Common check script: check.sh
Local invocation: ./check.sh
CI invocation: bash ./check.sh
Script runs pytest and returns a non-zero exit status if test fails
- Prerequisites and hook installation:
Python and pytest must be installed
Activate environment with: source /opt/python-venv/sccm-4910/bin/activate
Install hook with: cp hooks/pre-commit .git/hooks/pre-commit
Give it executable permissions: chmod +x .git/hooks/pre-commit
The hook runs check.sh before allowing the commit
- Blocked commit attempt: 
Base commit - 7dbb4f1c89b8ecbd2a7558809676f01755236b28
Working-tree state: hooks/pre-commit newly created and staged. test_hook_failure.py is a temporary failing test and was staged to trigger the hook
Transcript:
(sccm-4910) tolkien@vdi-scc-sfl-021:~/h-drive/calculator$ git commit -m "Check failing test blocks commit"
=== Calculator quality gate ===
================================================================================= test session starts ==================================================================================
platform linux -- Python 3.12.3, pytest-9.1.1, pluggy-1.6.0 -- /opt/python-venv/sccm-4910/bin/python3
cachedir: .pytest_cache
rootdir: /home/tolkien/h-drive/calculator
collected 7 items / 1 error

======================================================================================== ERRORS ========================================================================================
________________________________________________________________________ ERROR collecting test_hook_failure.py _________________________________________________________________________
test_hook_failure.py:1: in <module>
    assert 1 == 2
E   assert 1 == 2
=============================================================================== short test summary info ================================================================================
ERROR test_hook_failure.py - assert 1 == 2
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
=================================================================================== 1 error in 0.22s ===================================================================================
Therefore the hook blocked the commit
- Permitted commit after the fix:
Resulting hash: e0e08f1a0124626d84be0eae8135737d87ca8219
Transcript:
git commit -m "Add pre-commit hook and evidence"
=== Calculator quality gate ===
================================================================================= test session starts ==================================================================================
platform linux -- Python 3.12.3, pytest-9.1.1, pluggy-1.6.0 -- /opt/python-venv/sccm-4910/bin/python3
cachedir: .pytest_cache
rootdir: /home/tolkien/h-drive/calculator
collected 7 items

test_calculator.py::test_add PASSED                                                                                                                                              [ 14%]
test_calculator.py::test_divide PASSED                                                                                                                                           [ 28%]
test_calculator.py::test_subtract PASSED                                                                                                                                         [ 42%]
test_calculator.py::test_multiply PASSED                                                                                                                                         [ 57%]
test_calculator.py::test_divide_uneven PASSED                                                                                                                                    [ 71%]
test_calculator.py::test_circleArea PASSED                                                                                                                                       [ 85%]
test_calculator.py::test_processCalculation PASSED                                                                                                                               [100%]

================================================================================== 7 passed in 0.06s ===================================================================================
QUALITY GATE PASSED
[coursework e0e08f1] Add pre-commit hook and evidence
 2 files changed, 39 insertions(+), 3 deletions(-)
 create mode 100644 hooks/pre-commit

- Hook limitations and independent CI checks:
The local pre-commit hook can be bypassed or disabled, therefore cannot be the sole quality check. 
An independent check is run through github actions by running check.sh following pushes or pull requests.
This means that tests are still checked remotely even if the hook is bypassed or disabled
The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs:
Normal:
Command: python3 batch_runner.py data/normal.csv evidence/normal-results.csv
Output: evidence/normal-results.csv
6 succeeded 0 failed

Mixed:
Command: python3 batch_runner.py data/mixed.csv evidence/mixed-results.csv
Output: evidence/mixed-results.csv
Diagnostics: evidence/mixed-run.txt
4 succeeded 4 failed
Errors: 
INVALID_NUMBER x2
DIVISION_BY_ZERO
UNKNOWN_OPERATION

- Container build/run commands and image tag:
Command: docker build -t calculator:1.0 .
Image tag: calculator:1.0
Normal CSV run command: docker run --rm -v "$(pwd)/data:/data" -v "$(pwd)/evidence/docker:/output" calculator:1.0 /data/normal.csv /output/normal-results.csv
Mixed CSV run command: docker run --rm -v "$(pwd)/data:/data" -v "$(pwd)/evidence/docker:/output" calculator:1.0 /data/mixed.csv /output/mixed-results.csv
- Input/output transfer:
The data directory is mounted inside the container "/data", therefore the container can read the input CSV files
My evidence/docker directory is mounted in "/output" , allowing the generated CSVs to be outputted back to the computer
- Mixed-run interpretation:
8 records: 4 succeeded 4 failed
Errors were: INVALID_NUMBER twice, DIVISION_BY_ZERO, and UNKNOWN_OPERATION
The batch continued to process inputs even after errors to produce later successful results
- Python version and Docker environment:
python:3.11-slim
Docker: Podman 4.9.3

Evidence files:
evidence/docker/normal-results.csv
evidence/docker/mixed-results.csv
evidence/docker/mixed-run.txt

## 5. Container checks in CI during development

- Checked-out source commit and CI run:(sccm-4910)
URL: https://github.com/samtolkien/calculator/actions/runs/50122843863
Hash: e8629f106f26b6964f7cede354beba71c2b6bde8
Saved files:
evidence/r11-log.txt
evidence/r11-summary.png

- Test gate, image build and smoke-test outcomes:
The workflow ran bash ./check.sh and all 7 tests passed
Docker image successfully built with tag calculator:ci
Smoke test ran successfully - processed 3 records, 3 succeeded 0 failed
GitHub actions run completed successfully
- Smoke fixture and expected-output check:
Input file: docker-smoke/input.csv  Contains add multiply and divide calculations
Expected output file: docker-smoke/expected.csv
Smoke test script file: docker-smoke/smoke-test.sh  Compares the generated CSV against the expected CSV using diff
 
- Failure handling:
Smoke test script uses set -e so it stops when a command fails
If the docker container fails, smoke test fails
If generated csv is different to the expected csv, diff returns a non zero status
This causes GitHub actions job to fail, this prevents an incorrect result returning as successful 

## 6. Reproduction notes

- Checkout tested during development: fcee9b0
- Documented setup and commands tried: README.md set up instructions. This includes environment activation, test commands, batch processing and docker commands
- Outcome and any limitations: All 7 tests passed, normal batch processing resulted in 6 successful results, mixed bath processing resulted in 4 successful 4 failed,
Docker runs and smoke tests passed. Pre-commit hook was verified.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
