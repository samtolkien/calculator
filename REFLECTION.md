#Design Choice: Error Handling
I chose to return specific error codes so that the response can be received with clear and specific feedback to the user. This ensures users know what exactly went wrong, such as 
UNKNOWN_OPERATION error - which the user can then understand what has happened so they can fix it. Each calculation has their own error code so the user can navigate what went wrong 
for each individual calculation. Using an error code in the tuple instead of just stopping the program completely is extremely useful as it allows the rest of the calculations in
the csv to be processed even if there are other errors in the csv for other calculations. 

#Testing:
I created tests for both the individual calculator functions and the process calculation function. Specifically I tested the add, subtract, divide, and multiply functions to ensure
they would return the expected results. I made sure the actual mathematical calculations work correctly before implementing this on batches.
I then tested the process_calculation function separately, because it tests more than whether the maths works correctly. My tests were focussed on whether the operation was known,
input values were valid and indeed numbers not words like "three". I also tested for correct detection of division by zero. 

#Failure diagnosis:
I encountered an issue with the docker smoke-test. This was where the generated CSV was compared against the expected CSV using diff. The problem was that the generated output
could contain windows style line endings, while the expected file used unix style. 
I solved this issue by adding this command: sed -i 's/\r$//' "$OUTPUT_DIR/results.csv"
This command removes the windows style ending.


#Local/CI consistency
I utilise the same check.sh script locally, in my pre-commit hook and GitHub actions. I do this so the same tests are used in both environments, therefore eliminating the chance of 
something passing locally but failing in CI because of different tests. Also, it means I can investigate a failed test before it reaches GitHub, being more time efficient. Overall,
it makes the CI process more reliable because it follows the same quality gate checks as from the local development.

#Containers
I used containers because users typically need the suitable python environment to run my python written calculator. Not all users have this set up on their computer. Docker can
package the application into an image meaning it can run from the container without needing a local python set up. This allows for consistency across all users since the application
should behave the same way, it also allows for isolation because the application runs its own container rather than relying on the host environment. 

#Limitations
My smoke test only checks a small sample of the calculator's behaviour, since it only consists of 3 calculations with three operations. The smoke test can confirm that those
calculations will always work but because I havent smoke tested every possible calculation, it cannot prove every one will work. The smoke test also doesn't detect whether invalid
inputs are handled correctly, whether it works on every operating system or docker configuration, and whether it can handle very large csv files.

#Future improvements
My next improvement would be testing the calculator with much larger csv files to assess whether it can process them correctly and successfully, in the same manner as smaller CSVs.
My current tests are on quite small CSVs so I cannot prove yet that the calculator can process large CSV files, and whether performance issues could occur, how long it would take,
and whether the batch runner will continue running past errors for the rest of the file.



