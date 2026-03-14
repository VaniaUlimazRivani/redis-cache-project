from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.use_cases.get_student import GetStudentUseCase

app = FastAPI(title="Student Data Service")


class StudentResponse(BaseModel):
    nim: str
    name: str
    major: str


class LookupResponse(BaseModel):
    source: str
    student: StudentResponse


@app.get("/students/{nim}", response_model=LookupResponse)
def get_student(nim: str):
    use_case = GetStudentUseCase()
    result = use_case.execute(nim)
    if result["student"] is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return {
        "source": result["source"],
        "student": result["student"],
    }
