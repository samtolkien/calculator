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
- Feature branch and PR: coursework,  PRc pending [name, URL and saved PR file in evidence/]
- Self-review: Pending Step 4 [what you checked in the diff and the outcome]
cc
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

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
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
