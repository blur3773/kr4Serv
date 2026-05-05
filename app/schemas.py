from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr, conint, constr


class ErrorResponse(BaseModel):
    error_type: str
    message: str


class ValidationErrorResponse(BaseModel):
    error_type: str
    message: str
    errors: list[dict]


class UserValidationIn(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


class UserIn(BaseModel):
    username: str
    age: int


class UserOut(BaseModel):
    id: int
    username: str
    age: int
