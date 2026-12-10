# IDOR and BOLA Security Testing Lab

A beginner-friendly API security project demonstrating unauthenticated data exposure and Broken Object Level Authorization (BOLA), with vulnerability reproduction, remediation and automated security testing.

## Project Overview

This project uses a deliberately vulnerable local FastAPI application to demonstrate how insecure API authorization can expose another user's records.

It also demonstrates how to fix the vulnerability using server-side ownership validation.

**Environment:** Local testing only  
**Language:** Python 3.11  
**Framework:** FastAPI  
**Testing:** cURL, Pytest and FastAPI TestClient

## Features

- Local API development using FastAPI
- Demonstration of unauthenticated student data exposure
- Simulated authentication using Bearer tokens
- BOLA/IDOR vulnerability demonstration
- Server-side ownership validation
- Automated authorization tests
- Vulnerability assessment report with CVSS 3.1

## Project Structure

```text

IDOR_BOLA_POC/
│
├── evidence/
│   ├── unauthenticated_access.txt
│   ├── bola_cross_user_access.txt
│   ├── remediation_results.txt
│   ├── automated_test_results.txt
│   ├── dashboard_unauthenticated_access.txt
│   ├── task1_student_a_response.png
│   ├── task1_devtools_network.png
│   ├── task1_curl_reproduction.png
│   ├── task1_url_parameter_tampering.png
│   ├── task1_url_parameter_fuzzing.png
│   └── url_parameter_fuzzing_results.txt
│
├── static/
│   └── dashboard.html
│
├── main.py
├── test_main.py
├── url_parameter_fuzz.py
├── requirements.txt
├── Vulnerability_Report.md
├── README.md
└── .gitignore

```

The Python virtual environment (`venv`) is local and is not intended to be uploaded to GitHub.

## Installation

Clone the repository:

```bash
git clone https://github.com/diksha-zyber/idor-bola-security-lab.git
```

Enter the project directory:

```bash
cd idor-bola-security-lab
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```
## Task 1 – Black-Box Reconnaissance & URL Parameter Testing

### Objective
Demonstrate how an API can expose student records when it accepts a user-controlled identifier without authentication.

### Implementation
- Created a local student dashboard using HTML and JavaScript.
- Used the URL parameter `userId` to select a student record.
- Created an intentionally vulnerable FastAPI endpoint.
- Inspected API requests using Chrome Developer Tools.
- Reproduced unauthenticated requests using PowerShell cURL.
- Tested two synthetic student records: IDs 101 and 104.
-Created a Python script to automate student-ID enumeration against the local API endpoint.
- Tested IDs 100–105 and recorded HTTP 200 and 404 responses.

### Test Results

| Test | Result |
|---|---|
| Student A (101) | HTTP 200 OK |
| Student B (104) | HTTP 200 OK |
| Authorization header | Not provided |
| Session cookie | Not provided |
| Student ID 999 | HTTP 404 Not Found |
| URL parameter changed from 101 to 104 | Student B displayed |
| Invalid identifier handling | Verified |
### Evidence
Screenshots and test observations are available in the `evidence/` directory.
- `url_parameter_fuzzing_results.txt` – Automated testing results.
- `task1_url_parameter_fuzzing.png` – Screenshot of fuzzing output.
- `url_parameter_fuzz.py` – Python testing script.

### Security Learning
This exercise demonstrates why APIs must enforce authentication and server-side object-level authorization rather than trusting user-controlled identifiers.

Manual URL parameter manipulation was performed using student IDs
101, 104, and 999 to observe the API's response to valid and invalid identifiers.

**Note:** This is a controlled educational demonstration using a self-created local application and synthetic data. No external production application was tested.