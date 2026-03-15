import requests
from base64 import b64encode
import time

# Simple Python code to test
source_code = 'print("Hello World")'

c_code = """
#include <stdio.h>

int main(){
    printf("Hello World in C");
    return 0;
}
"""

source_code = c_code
# Encode in Base64
encoded_source = b64encode(source_code.encode("utf-8")).decode("utf-8")

# Create submission
url = "http://localhost:2358/submissions/?base64_encoded=true"
data = {
    "source_code": encoded_source,
    "language_id": 50,  # Python 3: 71, C: 50
}

response = requests.post(url, json=data)
token = response.json().get("token")
print("Submission token:", token)

# Poll until the job is done
while True:
    result = requests.get(
        f"http://localhost:2358/submissions/{token}?base64_encoded=false"
    ).json()
    status = result.get("status", {}).get("description")

    if status not in ["In Queue", "Processing"]:
        break

    print(f"Status: {status}, waiting...")
    time.sleep(1)  # wait 1 second before polling again

# Print final result
print("Status:", result.get("status", {}).get("description"))
print("stdout:", result.get("stdout"))
print("stderr:", result.get("stderr"))
print("compile_output:", result.get("compile_output"))
print("message:", result.get("message"))
