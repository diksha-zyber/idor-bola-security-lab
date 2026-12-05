

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

security = HTTPBearer()

# Demo users and their authentication tokens
users = {
    "token-user-a": "User A",
    "token-user-b": "User B"
}

# Student records
students = {
    101: {
        "id": 101,
        "name": "Student A",
        "email": "studenta@example.test"
    },
    104: {
        "id": 104,
        "name": "Student B",
        "email": "studentb@example.test"
    }
}

# Record ownership
student_owners = {
    101: "User A",
    104: "User B"
}


@app.get("/")
def home():
    return {
        "message": "IDOR/BOLA Security Testing Lab",
        "status": "Running"
    }


# INTENTIONALLY VULNERABLE ENDPOINT - TASK 1 DEMONSTRATION
@app.get("/api/demo/students/{student_id}")
def demo_get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Deliberately no authentication or ownership check.
    return students[student_id]


# Check whether the user has a valid demo token
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    if token not in users:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token"
        )

    return users[token]


# REMEDIATED ENDPOINT - OWNERSHIP CHECK IMPLEMENTED

@app.get("/api/students/{student_id}")
def get_student(
    student_id: int,
    current_user: str = Depends(get_current_user)
):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Check whether the logged-in user owns this record
    if student_owners[student_id] != current_user:
        raise HTTPException(
            status_code=403,
            detail="Access denied: You do not own this student record"
        )

    return {
        "requested_by": current_user,
        "student": students[student_id]
    }
