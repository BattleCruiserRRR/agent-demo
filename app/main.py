import os
import time
from typing import Any, Dict

from fastapi import FastAPI
from pydantic import BaseModel
from prometheus_fastapi_instrumentator import Instrumentator


AGENT_NAME = os.getenv("AGENT_NAME", "demo-agent")
AGENT_VERSION = os.getenv("AGENT_VERSION", "0.1.0")


class InvokeRequest(BaseModel):
    message: str
    context: Dict[str, Any] | None = None


app = FastAPI(
    title="Demo Agent",
    description="A minimal Agent service for local CI/CD/GitOps demo.",
    version=AGENT_VERSION,
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "agent": AGENT_NAME,
        "version": AGENT_VERSION,
    }


@app.get("/metadata")
def metadata():
    return {
        "name": AGENT_NAME,
        "version": AGENT_VERSION,
        "protocol": "http",
        "endpoints": {
            "health": "/health",
            "invoke": "/invoke",
            "metrics": "/metrics",
        },
        "capabilities": [
            "echo",
            "simple-reasoning-demo",
        ],
    }


@app.post("/invoke")
def invoke(req: InvokeRequest):
    start = time.time()

    output = {
        "agent": AGENT_NAME,
        "version": AGENT_VERSION,
        "input": req.message,
        "context": req.context or {},
        "output": f"hello, I received: {req.message}",
        "latency_ms": round((time.time() - start) * 1000, 2),
    }

    return output


Instrumentator().instrument(app).expose(app)
