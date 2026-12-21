# NEXUS-AI — Multi-Agent Support & Decision Intelligence

A futuristic multi-agent customer-support workspace with a 3D-inspired command centre, live agent activity, case triage, and a FastAPI backend starter.

## Experience
- Dark glassmorphism interface with electric cyan, violet, and magenta accents
- Animated neural-core visualization and connected specialist agents
- Case queue, orchestration timeline, confidence indicators, and usage metrics
- Responsive layout with reduced-motion support

## Stack
- Frontend: React, Vite, Three.js via React Three Fiber, Drei, Framer Motion, Lucide
- Backend starter: FastAPI, Pydantic, Uvicorn
- Agent orchestration integration point: LangGraph (add provider credentials before enabling live model calls)

## Run locally
### Frontend
```bash
npm install
npm run dev
```

### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Set `VITE_API_URL=http://localhost:8000` in a root `.env` file if you want the UI to use the API health endpoint.

## Important
The initial commit provides a polished frontend prototype and a safe API scaffold. Live LLM agents, authentication, persistent memory, and production monitoring still need provider credentials and implementation. Do not expose API keys in the browser.
