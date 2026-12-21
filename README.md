# NEXUS-AI — Multi-Agent Support & Decision Intelligence

A futuristic multi-agent customer-support workspace with a React/Three.js frontend, Streamlit prototype dashboard, and FastAPI backend scaffold.

## Deploy on Streamlit Community Cloud
Set **Main file path** to `streamlit_app.py`.

**Do not use `backend/main.py` as the Streamlit entry point.** That file defines a FastAPI app, not a Streamlit script. The 404 health-check in the deployment log is consistent with the wrong entry point being selected.

## Run Streamlit locally
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Run the React + 3D frontend locally
```bash
npm install
npm run dev
```

## Run the FastAPI backend locally
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## Stack
- Frontend: React, Vite, Three.js via React Three Fiber, Drei, Framer Motion, Lucide
- Streamlit prototype: Streamlit, Pandas, custom CSS
- Backend: FastAPI, Pydantic, Uvicorn
- Planned orchestration: LangGraph; live model calls require server-side provider credentials

## Important
Dashboard metrics and cases are illustrative prototype data. Live multi-agent orchestration, authentication, persistent memory, and production monitoring are not implemented yet. Never commit provider API keys.


## Live LangGraph support workflow

The React assistant now calls `POST /api/v1/support/triage`. The FastAPI service runs a LangGraph workflow with five specialist stages:

1. **Supervisor** — classifies the issue, sets priority, and flags sensitive cases.
2. **Research** — identifies evidence and missing policy/account information. It does not invent policy facts.
3. **Analysis** — assesses likely causes, safe next steps, and confidence.
4. **Response** — drafts a customer-facing reply without claiming actions were performed.
5. **Escalation** — adds a human-review step when the supervisor flags risk or confidence is low.

### Deploy the backend

Deploy the `backend/` directory as a Python web service (for example, on Render).

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Root directory: `backend`
- Environment variables:
  - `OPENAI_API_KEY`: server-side OpenAI API key (required for live model calls)
  - `FRONTEND_ORIGIN`: deployed React frontend origin; default allows local Vite development

Health check: `/health`. API documentation: `/docs`.

### Connect the React frontend

Set `VITE_API_URL` in the frontend hosting environment to the deployed backend base URL, then rebuild/redeploy the frontend. For local development, copy `.env.example` to `.env`, set `VITE_API_URL=http://localhost:8000`, and run `npm run dev`.

### Safety and current limitations

- Keep `OPENAI_API_KEY` only in backend environment secrets. Never add it to a `VITE_*` variable or commit a real key.
- The Research agent currently reasons over the customer message only. A document-backed retrieval/knowledge-base connector is a separate integration milestone.
- The workflow drafts responses; it does not access customer accounts, issue refunds, change subscriptions, or send messages.
- Cases and analytics on the dashboard remain illustrative demo data. Only the assistant triage flow is connected to the live workflow.
- Model calls incur provider usage charges and can fail; the API returns an error rather than silently pretending a request was completed.
