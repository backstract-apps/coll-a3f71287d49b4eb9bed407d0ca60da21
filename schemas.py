from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    teacher_id: Optional[int]=None


class ReadCourses(BaseModel):
    name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    teacher_id: Optional[int]=None
    class Config:
        from_attributes = True


class Teachers(BaseModel):
    name: Optional[str]=None


class ReadTeachers(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    grade: Optional[str]=None


class ReadGrades(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    grade: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    teacher_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: Optional[int]=None
    name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    teacher_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostTeachers(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeachersTeacherId(BaseModel):
    teacher_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutEnrollmentsEnrollmentId(BaseModel):
    enrollment_id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostGrades(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PutGradesGradeId(BaseModel):
    grade_id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    grade: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

