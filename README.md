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
