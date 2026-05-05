from __future__ import annotations

from itertools import count
from threading import Lock

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import CustomExceptionA, CustomExceptionB
from app.models import Product
from app.schemas import ErrorResponse, UserIn, UserOut, UserValidationIn, ValidationErrorResponse

app = FastAPI(title="KR4 FastAPI project")

memory_db: dict[int, dict] = {}
_id_seq = count(start=1)
_id_lock = Lock()


def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)


def reset_memory_state() -> None:
    global _id_seq
    memory_db.clear()
    _id_seq = count(start=1)


@app.exception_handler(CustomExceptionA)
async def handle_custom_exception_a(_, exc: CustomExceptionA):
    print(f"CustomExceptionA: {exc.message}")
    payload = ErrorResponse(error_type=exc.error_type, message=exc.message)
    return JSONResponse(status_code=exc.status_code, content=payload.model_dump())


@app.exception_handler(CustomExceptionB)
async def handle_custom_exception_b(_, exc: CustomExceptionB):
    print(f"CustomExceptionB: {exc.message}")
    payload = ErrorResponse(error_type=exc.error_type, message=exc.message)
    return JSONResponse(status_code=exc.status_code, content=payload.model_dump())


@app.exception_handler(RequestValidationError)
async def handle_validation_error(_, exc: RequestValidationError):
    print(f"Validation error: {exc.errors()}")
    payload = ValidationErrorResponse(
        error_type="validation_error",
        message="Request validation failed",
        errors=exc.errors(),
    )
    return JSONResponse(status_code=422, content=payload.model_dump())


@app.get("/demo/exception-a", response_model=ErrorResponse)
def trigger_exception_a(allowed: bool = False):
    if not allowed:
        raise CustomExceptionA("Condition for endpoint A was not met")
    return ErrorResponse(error_type="ok", message="No error")


@app.get("/demo/exception-b/{resource_id}", response_model=ErrorResponse)
def trigger_exception_b(resource_id: int):
    existing_ids = {1, 2}
    if resource_id not in existing_ids:
        raise CustomExceptionB(f"Resource with id={resource_id} not found")
    return ErrorResponse(error_type="ok", message="Resource exists")


@app.post("/demo/validate-user")
def validate_user(payload: UserValidationIn):
    return {"message": "User payload is valid", "user": payload.model_dump()}


@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if product is None:
        raise CustomExceptionB(f"Product with id={product_id} not found")
    return {
        "id": product.id,
        "title": product.title,
        "price": product.price,
        "count": product.count,
        "description": product.description,
    }


@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    user_id = next_user_id()
    memory_db[user_id] = user.model_dump()
    return {"id": user_id, **memory_db[user_id]}


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in memory_db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **memory_db[user_id]}


@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if memory_db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)
