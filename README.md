# Calculator
A python calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
add, subtract, multiply and divide two numbers; 
also does batch calculations from the files in data 

## How to run?
Run: 'python3 calculator.py' / 'python3 batch_runner.py' for batch calculations 
Operations: + - * / (two numbers)
input: first number, followed by operations, followed by secondary number 

The program prints 'Result:' followed by answer.

## Acceptance criteria
accurate results given after the the batch runner uses the information in 'data/'
batch calculations from 'data/' are given according to the 'requirements.md'

## Acknowledgements 
resused lab material: 'calculator.py', the test 'test_calculator.py', documents including the 'README.md' and REQUIREMENTS.md' and 'run.sh' and 'check.sh'
coursework material given: 'batch_runner.py', batch_calculator.py

## prerequisits
activate pytest environment: source /opt/python-venv/sccm-4910/bin/activate

run the check.sh through the terminal - type:
chmod +x check.sh
./check.sh

install the hook through the terminal everytime you clone - type:
chmod +x check.sh hooks/pre-commit
cp hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit

## Dockerfile
build the image using: 
docker build -t calculator-batch1.0 . 

to get the input from data/ and output it into evidence/ :
normal: docker run --rm -v "$(pwd)/data:/app/data:z" -v "$(pwd)/evidence:/app/evidence:z" localhost/calculator-batch:1.0 data/normal.csv evidence/docker-normal-results.csv

mixed: docker run --rm -v "$(pwd)/data:/app/data:z" -v "$(pwd)/evidence:/app/evidence:z" localhost/calculator-batch:1.0 data/mixed.csv evidence/docker-mixed-results.csv

##AI use 
not used AI for my work

