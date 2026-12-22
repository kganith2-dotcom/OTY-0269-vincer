# FIRELINE AI 360 — Accuracy-first starter v2

A modular foundation for the Mission 01 wildfire decision-support prototype.

## Non-negotiable scientific rules
1. The organiser's official datasets are the source of truth. They have not yet been supplied in this workspace.
2. Synthetic demo layers are only for software smoke tests and interface development.
3. The current spread kernel is a transparent **prototype**, not a validated Rothermel implementation.
4. Do not call a risk score a calibrated probability unless calibration has been measured.
5. Do not claim improved containment until paired baseline/optimised experiments have been run.

## PS1 simulation contract
- Grid: 64 rows × 64 columns.
- Cell size: 100 m × 100 m (1 hectare per cell).
- Time step: 10 minutes.
- Core simulation must be runnable locally/offline.

## Setup — Windows PowerShell
```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m pytest -q
python -m streamlit run dashboard/app.py
```
If activation is blocked, use `.venv\Scripts\python.exe` instead of `python`.

## Google Colab
Upload and extract this ZIP, then:
```python
%cd FIRELINE_AI_360_v2
!pip install -r requirements.txt
!pytest -q
```
Use Colab for data profiling and model experiments. Keep reusable code in `src/`, not only in notebooks.

## Current implementation status
- Implemented: grid contract, synthetic smoke-test environment, deterministic seeded spread prototype, Monte Carlo ensemble wrapper, basic metrics, starter dashboard and tests.
- Not implemented: official-data adapter, calibrated Rothermel model, trained ignition model, agent coordination, OR-Tools allocation, SHAP explanations, validated scenario comparison.
- These are explicit next milestones, not features to claim as complete.

## Data integration checklist
When official files arrive:
1. Inventory file types, CRS, units, time coverage, spatial extent and licence/use restrictions.
2. Identify fuel model, fuel load/depth, fuel moisture, wind, slope, aspect, elevation, weather and fire perimeter/ignition labels if available.
3. Check nodata, missingness, alignment, resolution and timestamps.
4. Resample/reproject to the required 64×64 grid using scientifically appropriate methods.
5. Preserve raw files unchanged; write processed outputs and a data manifest.
6. Create spatial/temporal holdouts before training.
7. Calibrate and validate against observed fire behaviour if reference observations exist.

## Team ownership
- Member 1: `src/data_engine/`, `src/prediction/`
- Member 2: `src/simulation/`, `src/agents/`, `src/optimisation/`
- Member 3: `dashboard/`, `src/evaluation/`, integration and docs

Use a shared Git repository, feature branches, pull requests and pinned dependency versions before final submission.
