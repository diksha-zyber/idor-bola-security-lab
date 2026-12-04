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
│   └── automated_test_results.txt
│
├── main.py
├── test_main.py
├── Vulnerability_Report.md
└── README.md
```

The Python virtual environment (`venv`) is local and is not intended to be uploaded to GitHub.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Enter the project directory:

```bash
cd IDOR_BOLA_POC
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
python -m pip install fastapi uvicorn pytest httpx
```

## Running the Application

Start the local API server:

```bash
python -m uvicorn main:app --reload
```

The application will be available at:

`http://127.0.0.1:8000`

## Demo Accounts

| User | Demo token | Owned record |
|---|---|---|
| User A | token-user-a | Student 101 |
| User B | token-user-b | Student 104 |

These are hardcoded demonstration tokens for a local security lab, not production authentication credentials.

## Security Testing

Example request using User A's token:

```bash
curl.exe -i -H "Authorization: Bearer token-user-a" http://127.0.0.1:8000/api/students/101
```

Expected result: `200 OK`.

Attempt to access User B's record:

```bash
curl.exe -i -H "Authorization: Bearer token-user-a" http://127.0.0.1:8000/api/students/104
```

Expected result after remediation: `403 Forbidden`.

## Automated Testing

Run the automated tests:

```bash
python -m pytest -v
```

The project includes four authorization tests covering:

1. User A accessing their own record.
2. User A being blocked from User B's record.
3. User B accessing their own record.
4. User B being blocked from User A's record.

All four tests passed in the recorded test run.

## Vulnerability Remediation

The BOLA vulnerability was fixed by checking whether the authenticated user owns the requested student record.

Unauthorized access attempts are rejected with HTTP `403 Forbidden`.

See `Vulnerability_Report.md` for the full assessment, reproduction steps, impact, CVSS assessment and remediation details.

## Evidence

The `evidence/` directory contains the recorded results of the manual and automated tests.

## Disclaimer

This project is an educational security simulation using a self-created local API and synthetic student information.

It is not a report of a vulnerability discovered in a real production application. Testing is intended for the local environment only.