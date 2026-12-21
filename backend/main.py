import os
from datetime import datetime, timezone
from functools import lru_cache
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from langchain_core.exceptions import LangChainException

app = FastAPI(title="NEXUS-AI API", version="2.0.0",
              description="LangGraph-powered multi-agent support decision intelligence.")

origins = [origin.strip() for origin in os.getenv("FRONTEND_ORIGIN", "http://localhost:5173,http://127.0.0.1:5173").split(",") if origin.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

class SupportRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    conversation_id: str | None = None

@lru_cache(maxsize=1)
def get_graph():
    from orchestration import build_support_graph
    return build_support_graph()

@app.get("/")
def root():
    return {"name": "NEXUS-AI", "status": "online", "workflow": "LangGraph", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "healthy", "workflow": "langgraph", "timestamp": datetime.now(timezone.utc).isoformat()}

@app.get("/api/v1/agents")
def agents():
    return {"agents": [
        {"name": "Supervisor", "role": "Task routing and priority classification"},
        {"name": "Research", "role": "Evidence review and missing information"},
        {"name": "Analysis", "role": "Reasoning, confidence and safe next steps"},
        {"name": "Response", "role": "Customer-facing reply drafting"},
        {"name": "Escalation", "role": "Human review routing when risk or uncertainty is high"}
    ]}

@app.post("/api/v1/support/triage")
def triage(payload: SupportRequest):
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=503, detail="Live agents are not configured. Add OPENAI_API_KEY to the backend environment variables.")
    try:
        result = get_graph().invoke({"message": payload.message, "conversation_id": payload.conversation_id or "",
                                     "trace": []})
        return {"conversation_id": payload.conversation_id, "status": "review_required" if result.get("requires_human_review") else "completed",
                "category": result.get("category", "General support"), "priority": result.get("priority", "Medium"),
                "research": result.get("research", ""), "analysis": result.get("analysis", ""),
                "response": result.get("response", ""), "confidence": result.get("confidence", 0),
                "requires_human_review": result.get("requires_human_review", False),
                "trace": result.get("trace", [])}
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Agent workflow failed: {str(exc)[:400]}") from exc
