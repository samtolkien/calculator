# Calculator coursework
A Python 3 calculator used from the Terminal, developed in SCCM4910.
The coursework is an extension of work already completed during practical sessions.
The main aim is to create a batch Calculator which is able to process a file of calculations.
The calculations will be read from a CSV file and an output CSV file will be produced with the results
The calculator supports addition, subtraction, multiplication and division. 
The calculator reports errors from invalid operations, invalid numbers, and division by zero.
The calculator will continue to process other calculations even following errors.

## Acceptance criteria
- Ability to perform addition, subtraction, multiplication and division
- Support positive/negative integers, ordinary decimals and zero where valid
- Handle invalid numbers and unsupported operations
- Detect division by 0 and produce an error message
- Produce an output CSV containing status, result and error code for each calculation
- Keep passing through the CSV even when errors occur  with individual calculations
- Keep the functionality of the original calculator 

## How to run the calculator
cd ~/h-drive/calculator
source /opt/python-venv/sccm-4910/bin/activate

#Check python and pytest availability
python3 --version
python3 -m pytest --version

#For the interactive calculator
./run.sh
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.
It will then ask again for the first number
Stop the program with CTRL C

# How to run the batch calculator 
python3 batch_runner.py input.csv output.csv

#How to run automated tests
./check.sh


#How to set up pre-commit hook
cp hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit

#How to build the docker image
docker build -t calculator:1.0 .

#How to run the calculator in docker
#normal batch
docker run --rm -v "$(pwd)/data:/data" -v "$(pwd)/evidence/docker:/output" calculator:1.0 /data/normal.csv /output/normal-results.csv
#mixed batch
docker run --rm -v "$(pwd)/data:/data" -v "$(pwd)/evidence/docker:/output" calculator:1.0 /data/mixed.csv /output/mixed-results.csv


#How to run the docker smoke test

#Build the image
docker build -t calculator:ci .

#Run the smoke test
bash ./docker-smoke/smoke-test.sh


#Continuous integration
GitHub actions automatically completes a quality gate, builds the docker image and runs the smoke test
The workflow is run from pushes or pull requests
The CI workflow uses python 3.11 and installs all dependencies before running the tests

#Release notes
This release extends original calculator made in the lab with interactive functions only to now a calculator with batch CSV processing

Key features:
Supports four mathematical operations through the batch calculator
Input validation
Error handling
Automated pytest tests
Reusable quality gate script
Git pre-commit hook
GitHub actions continuous integration
Docker image building and container execution
Automated docker smoke test


## AI declaration

ChatGPT was used to explain concepts, documentation and errors, develop ideas and suggest investigations.
In particular, AI was used to help understand the coursework requirements, explain programming and development concepts.

Assessed code, tests, Docker/CI configuration, scripts, hooks and reflection was done by myself.

I checked AI suggestions against coursework requirements, I verified my implementation through my own tests, command line runs, container testing and CI  results.

#Acknowledgement of lab material:
#What was made in labs:
calculator.py
test_calculator.py
run.sh
check.sh
Dockerfile
requirements-dev.txt
Calculator CI workflows


