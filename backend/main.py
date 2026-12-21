from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="NEXUS-AI API", version="1.0.0", description="API scaffold for the NEXUS-AI multi-agent support command centre.")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SupportRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    conversation_id: str | None = None

@app.get("/")
def root():
    return {"name": "NEXUS-AI", "status": "online", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}

@app.post("/api/v1/support/triage")
def triage(payload: SupportRequest):
    # Safe scaffold: replace this deterministic response with a LangGraph workflow.
    # Keep provider API keys on the server; never send secrets to the frontend.
    return {
        "conversation_id": payload.conversation_id,
        "status": "queued",
        "message": "Request accepted. Connect the LangGraph supervisor to enable live agent orchestration.",
        "received_characters": len(payload.message),
        "requires_human_review": False,
    }
