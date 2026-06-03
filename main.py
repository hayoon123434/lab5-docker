from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import json
import os

app = FastAPI(
    title="Courses API",
    description="광운대학교 오픈소스소프트웨어실습 - Lab 5 Docker",
    version="1.0.0"
)

DATA_FILE = "courses.json"


def load_courses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_courses(courses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)


if not os.path.exists(DATA_FILE):
    sample = [
        {"id": 1, "name": "오픈소스소프트웨어실습", "professor": "박규동", "credits": 3},
        {"id": 2, "name": "객체지향프로그래밍",        "professor": "김준수", "credits": 3},
        {"id": 3, "name": "이산수학",              "professor": "최민규", "credits": 3},
    ]
    save_courses(sample)


class Course(BaseModel):
    name: str
    professor: str
    credits: int


class CourseUpdate(BaseModel):
    name: Optional[str] = None
    professor: Optional[str] = None
    credits: Optional[int] = None


@app.get("/")
def root():
    return {"message": "Courses API is running!", "docs": "/docs", "courses": "/courses"}


@app.get("/courses")
def get_courses():
    return load_courses()


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    courses = load_courses()
    for c in courses:
        if c["id"] == course_id:
            return c
    raise HTTPException(status_code=404, detail="Course not found")


@app.post("/courses", status_code=201)
def create_course(course: Course):
    courses = load_courses()
    new_id = max((c["id"] for c in courses), default=0) + 1
    new_course = {"id": new_id, **course.dict()}
    courses.append(new_course)
    save_courses(courses)
    return new_course


@app.put("/courses/{course_id}")
def update_course(course_id: int, updat