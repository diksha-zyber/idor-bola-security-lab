
import requests

BASE_URL = "http://127.0.0.1:8000/api/demo/students/"

print("URL Parameter Fuzzing - Local Security Lab")
print("-" * 45)

for student_id in range(100, 106):
    url = f"{BASE_URL}{student_id}"

    response = requests.get(url)

    print(f"Student ID: {student_id} | Status: {response.status_code}")

    if response.status_code == 200:
        print("  Record:", response.json())
    elif response.status_code == 404:
        print("  Result: Student not found")

print("-" * 45)
print("Testing completed.")
