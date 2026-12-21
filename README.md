# FIRELINE AI 360

**OOTY HACKS 2026 — Mission 01: The Fireline**  
*Predict Earlier. Respond Faster. Protect Every Life.*

FIRELINE AI 360 is an autonomous multi-agent wildfire intelligence, predictive survival routing, emergency traffic coordination, hospital capacity matching, and self-healing disaster response platform combining a Lithos-inspired cinematic 3D web interface with a computational Python/FastAPI backend.

---

## Architecture Overview

- **Frontend (`frontend/`)**: React 18, TypeScript, Vite, Tailwind CSS, Three.js / React Three Fiber / Drei, Recharts, Zustand, Lucide React, PWA Service Worker.
  - **Cinematic Hero**: Pixel-aligned dual WebP Nilgiris landscapes (`hero-forest.webp` + `hero-thermal.webp`) with `0.1`-interpolated cursor spotlight reveal, `heroReveal` blur-rise animations, touch/keyboard toggle, and `prefers-reduced-motion` support.
  - **30 Interactive Dashboards (`/app/*`)**: Mission Control, 3D Digital Twin, Universal Datasets, Data Cleaning, AI Model Training Lab, Wildfire Prediction, Physics Simulation Lab, 26-Agent Command Centre, Firefighter Operations, OR-Tools Resource Optimisation, Predictive Survival Route Finder, Mobile Navigation HUD, Traffic Command, Dual Green Corridor, Ambulance Dispatch, Hospital Intelligence, Citizen SOS, Rescue Coordination, Civilian Evacuation, Shelter Management, Counterfactual AI Strategy Arena, Disaster Recovery, Performance Analytics, Explainable AI, Multilingual Assistant (EN/TA/HI/KN/TE/ML), System Reliability, Offline Intelligence, Chaos Engineering Lab, Incident Reports, and RBAC Settings.
- **Backend (`backend/`)**: FastAPI, Pydantic, SQLAlchemy (39-table schema supporting SQLite offline & PostgreSQL/PostGIS), Pandas, NumPy, SciPy, Scikit-learn, XGBoost, SHAP, NetworkX, Google OR-Tools CP-SAT, PyProj, Shapely, Rasterio, GeoPandas.
  - **Mandatory Simulation Grid**: Exact **64 × 64 (4,096 cells)** at **100 metres/cell (40.96 km²)**, 1 hectare/cell, **10-minute steps** with internal physical substeps.
  - **26 Independent Computational Agents (`AGENT-01`..`AGENT-26`)** communicating over an idempotent asynchronous Event Bus (`backend/agents/event_bus.py`).

---

## Local Installation & Execution

### 1. Backend Setup
```powershell
cd backend
python -m pip install -r requirements.txt
cd ..
uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```
OpenAPI documentation is automatically served at `http://127.0.0.1:8000/docs`.

### 2. Frontend Setup
```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```
Open `http://localhost:5173` in your browser. Vite proxies `/api` and `/ws` directly to `http://127.0.0.1:8000`.

### 3. Production / Docker Compose (Optional PostgreSQL + PostGIS + Redis)
```bash
cp .env.example .env
docker compose up --build
```

### 4. Automated Verification Suite
```powershell
python -m pytest -v
```
Tests cover mandatory 64×64 grid compliance, D01–D20 Universal Dataset ingestion/cleaning/rejection, simulation determinism, Predictive Survival Routing road rejection and unfeasible route handling, duplicate ambulance/reservation guards, RBAC authorization, the 27-stage Full Mission Demo, and the 21-stage Autonomous Survival Test.

---

## Data & Simulation Transparency

- Generated imagery (`frontend/public/assets/*.webp`) is strictly labelled as synthetic interface visualization and never used as scientific training evidence.
- Synthetic Nilgiris demonstration datasets live in `datasets/demo/`, kept separate from uploaded/organiser datasets in `datasets/raw/` and `datasets/processed/`.
- Real-world traffic hardware control and live 112 PSAP dispatch remain disabled by default; simulated traffic (`LABELLED_TRAFFIC_ESTIMATOR` / optional local `SUMO/TraCI`) and synthetic hospitals are explicitly labelled.
