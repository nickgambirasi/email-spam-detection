from fastapi import FastAPI

from common.routers import status_ok
from .router import router

app = FastAPI()
app.include_router(status_ok.router, prefix="/health")
app.include_router(router, prefix="")