import requests
from dotenv import load_dotenv
import os

load_dotenv()

# Example C code
c_code = """
#include <stdio.h>

int main() {
    printf("hello, world in C\\n");
    return 0;
}
"""

# Example Python code
python_code = 'print("Hello World")'

# Choose which code to run
source_code = python_code  # change to c_code if you want C

# Local Judge0 API URL
url = "http://localhost:2358/submissions/?wait=true"

# Payload for Judge0
data = {
    "source_code": source_code,
    "language_id": 71,  # Python 3; C would be 50 (C GCC 9.2.0) or whatever your Judge0 uses
}

# Make the POST request
response = requests.post(url, json=data)  # using json= avoids manual dumps

# Parse result
result = response.json()

# Print the output
print("Status:", result.get("status", {}).get("description"))
print("stdout:", result.get("stdout"))
print("stderr:", result.get("stderr"))
print("compile_output:", result.get("compile_output"))
print("message:", result.get("message"))
