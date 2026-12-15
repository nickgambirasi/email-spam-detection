from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

import requests

from common.routers import status_ok
from services import messages, spam_detection

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.exception_handler(RequestValidationError)
def validation_exception_handler(_: Request, exc: RequestValidationError):
    return JSONResponse(
        content=jsonable_encoder({
            "detail": exc.errors(),
            "body": exc.body
        }),
        status_code=400
    )

app.include_router(status_ok.router, prefix="/health")

app.mount(path="/messages", app=messages.app)
app.mount(path="/detect-spam", app=spam_detection.app)