# ASTROSENSE – Career Signature Intelligence (CFA vs MBA)

A bilingual-ready (English/Hindi/Gujarati) web + Windows-desktop-capable research application. The first implementation provides a React UI, FastAPI scoring API, SQLite/PostgreSQL-compatible persistence, JSON report export, and an auditable rule engine.

## Important scope and scientific status

The CFA/MBA planetary associations and weights originate from the supplied research framework. They are **proposed interpretative research hypotheses**, not universally established classical rules or empirically validated probabilities. Scores are comparative research indices, not probability of success. Do not use them as sole basis for education, employment or financial decisions.

This release has a functional scoring engine for manually entered, normalized evidence. It does **not** yet calculate a verified horoscope from birth data. The ephemeris adapter is deliberately gated: configure a properly licensed Swiss Ephemeris deployment and implement validation against a reference calculation before enabling automated chart generation.

## Architecture

- `frontend/`: React + Vite responsive interface; language switch; dark/light themes; birth settings; planetary, house, divisional and Dasha inputs; result comparison; JSON export.
- `backend/app/engine/rules.py`: versioned weights, house groups and career signature definitions.
- `backend/app/engine/scoring.py`: independent CFA/MBA weighted scores, combination evidence modifier, divisional support modifier, evidence coverage and classification.
- `backend/app/engine/ephemeris.py`: explicit adapter boundary; fails closed until a validated licensed integration is implemented.
- `backend/app/main.py`: FastAPI API and case persistence.
- `backend/app/db.py`: SQLAlchemy persistence (SQLite by default; PostgreSQL via `DATABASE_URL`).

## Run locally (Windows / macOS / Linux)

### 1. Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API docs: http://127.0.0.1:8000/docs

### 2. Frontend

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Vite proxies `/api` to the backend.

### 3. Docker

From project root:

```bash
docker compose up --build
```

Frontend: http://localhost:5173; API: http://localhost:8000/docs.

## Windows desktop packaging

Recommended wrapper: Electron or Tauri. The React/Vite frontend can be packaged as the desktop renderer. Bundle the FastAPI service as a sidecar executable (PyInstaller) or run it as a managed local service. For production, add signed installer, auto-update channel, data directory migration, backup/restore, crash logs and a code-signing certificate. The web build and API must be tested as separate processes before packaging. `docs/DEPLOYMENT.md` provides the release checklist.

## API

- `GET /api/health`
- `GET /api/rules`
- `POST /api/analyze` – calculate CFA and MBA signatures from submitted normalized evidence.
- `POST /api/cases` – save case and return analysis.
- `GET /api/cases` – list saved cases.
- `GET /api/cases/{id}` – retrieve case and recompute analysis.

## Scoring method

Each signature has nine weighted inputs: Mercury, Jupiter, Saturn, Sun, Mars, Venus, 8th-house support, strategic-house support, and financial/gain-house support. Weights sum to 100% for each signature and follow the supplied framework. Planet strengths and house supports are normalized 0–100 research inputs. Explicit planet relationship evidence adds a capped modifier (maximum +5). D1, D10 and D24 support contribute a separate small modifier. Dasha activation is stored and reported separately; it does not inflate aptitude scores.

## Before production use

1. Approve and version the astrological rulebook with explicit definitions for dignity, functional lordship, aspects, conjunction orbs, combustion, retrogression, planetary war and divisional dignity.
2. Specify deterministic calculation conventions for D1, D2, D9, D10 and D24; do not mix chart settings between cases.
3. Integrate licensed Swiss Ephemeris or another authorized ephemeris. Confirm timezone/DST/place geocoding and historical timezone correctness.
4. Validate planetary longitudes, ascendant, houses and divisional charts against JHora test fixtures over a representative date/time matrix.
5. Build a verified outcomes dataset and test inter-rater reliability, calibration, bias and out-of-sample performance. Until then, keep the score as a research index.
6. Add authentication, authorization, encryption, audit logs, consent, retention controls, database backups and secure deployment settings.

## Build the Windows installer (.exe)

The repository includes a Windows-native Electron + FastAPI sidecar packaging setup.
On a Windows 10/11 x64 build machine with Python 3.11+ and Node.js 20+, run
`build-windows.bat` from the repository root. The NSIS installer is written to
`frontend\\release\\`. It creates Start Menu and Desktop shortcuts and stores the
SQLite research database in the current user's application data directory.

Alternatively, push this repository to GitHub and run the **Build ASTROSENSE Windows Installer**
workflow from the Actions tab. Download the `ASTROSENSE-Career-Intelligence-Windows-x64`
workflow artifact after the job succeeds.

This installer packages the current research-input/scoring application. It does not enable
birth-data horoscope calculation: the Swiss Ephemeris adapter remains intentionally disabled
until licensing and chart validation are completed.
