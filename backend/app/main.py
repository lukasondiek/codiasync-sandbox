from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from .evaluator import MAX_EXPRESSION_LENGTH, CalcError, safe_eval

app = FastAPI(title="Calculator API", version="1.0.0")


class CalcRequest(BaseModel):
    expression: str = Field(min_length=1, max_length=MAX_EXPRESSION_LENGTH)


class CalcResponse(BaseModel):
    result: float


@app.exception_handler(CalcError)
async def calc_error_handler(_: Request, exc: CalcError) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc)})


@app.post("/calculate", response_model=CalcResponse)
async def calculate(payload: CalcRequest) -> CalcResponse:
    return CalcResponse(result=float(safe_eval(payload.expression)))
