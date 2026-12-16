# Calculator coursework
A Python 3 calculator used from the Terminal, developed in SCCM4910.
The coursework is an extension of work already completed during practical sessions.
The main aim is to create a batch Calculator which is able to process a file of calculations.
The calculations will be read from a CSV file and an output CSV file will be produced with the results

## Acceptance criteria
- Ability to perform addition, subtraction, multiplication and division
- Support positive/negative integers, ordinary decimals and zero where valid
- Handle invalid numbers and unsupported operations
- Detect division by 0 and produce an error message
- Produce an output CSV containing status, result and error code for each calculation
- Keep passing through the CSV even when errors occur  with individual calculations
- Keep the functionality of the original calculator 

## How to run it
Run: ./run.sh
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.
It will then ask again for the first number
Stop the program with CTRL C


## Sample test
cd ~/h-drive/calculator
./run.sh
6
*
7

Result: 42.0

Asks again for first number

## Testing the entire calculator
To activate the SCCM4910 environment and python 3: 
source /opt/python-venv/sccm-4910/bin/activate
python3 -m pytest --version

To access the correct directory:
cd ~/h-drive/calculator

Command for the test:
./check.sh

Expected passing result: 
=== Calculator quality gate ===
=================================================== test session starts ===================================================
platform linux -- Python 3.12.3, pytest-9.1.1, pluggy-1.6.0 -- /opt/python-venv/sccm-4910/bin/python3
cachedir: .pytest_cache
rootdir: /home/tolkien/h-drive/calculator
collected 5 items                                                                                                         

test_calculator.py::test_add PASSED                                                                                 [ 20%]
test_calculator.py::test_divide PASSED                                                                              [ 40%]
test_calculator.py::test_subtract PASSED                                                                            [ 60%]
test_calculator.py::test_multiply PASSED                                                                            [ 80%]
test_calculator.py::test_divide_uneven PASSED                                                                       [100%]

==================================================== 5 passed in 0.05s ====================================================
QUALITY GATE PASSED

To confirm exit status:
echo $?




## AI and sources

AI:
-  understanding the coursework steps and requirements
-  clarify programming concepts
-  discuss ideas and possible approaches

All implementation and testing work was completed independently

Acknowledgement of lab material:
What was made in labs:
calculator.py
test_calculator.py
run.sh
check.sh
Dockerfile
requirements-dev.txt
Calculator CI workflows


