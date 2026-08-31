import os
import socket
from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI()


def build_sample_response(endpoint: str) -> dict:
    return {
        "endpoint": endpoint,
        "message": "Sample API PoC is running",
        "hostname": socket.gethostname(),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/")
def read_root():
    return {"message": "Sample API PoC is running"}


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/readyz")
def readyz():
    return {"status": "ready"}


@app.get("/sampleapi1")
def sampleapi1():
    return build_sample_response("/sampleapi1")


@app.get("/sampleapi2")
def sampleapi2():
    response = build_sample_response("/sampleapi2")
    response["env"] = os.environ.get("APP_ENV", "dev")
    return response
