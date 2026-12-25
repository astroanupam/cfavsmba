# Deployment and Release Architecture

## Web production topology

- Frontend: static Vite build served through Nginx or equivalent TLS-enabled reverse proxy.
- API: FastAPI/Uvicorn behind reverse proxy; use multiple workers only after DB/session load testing.
- Database: PostgreSQL for multi-user production; SQLite is for local single-user research only.
- Files: encrypted object storage for exports/backups if cloud-hosted.
- Observability: structured application logs, API health checks, error reporting and audit events.

## Windows desktop topology

- UI: React production build embedded in Electron or Tauri shell.
- Calculation API: packaged FastAPI service as a sidecar process or a native Rust/Python calculation service.
- Storage: per-user application data directory; never write databases inside the installation directory.
- Packaging: signed installer, version metadata, migration runner, uninstaller and backup/restore utility.
- Offline mode: local SQLite database; optional authenticated sync to hosted PostgreSQL service.

## Security checklist

- Add user authentication and role-based access before multi-user deployment.
- Encrypt backups and sensitive birth data at rest; use TLS in transit.
- Keep secrets in environment variables or a secret manager.
- Add consent, retention/deletion, export and audit controls.
- Restrict CORS to production origins; the development wildcard must not ship.
- Add rate limiting, input validation, dependency scanning and signed releases.

## Calculation validation gates

1. Fix timezone database and DST rules; preserve UTC and original local time.
2. Verify geocoding coordinates and coordinate datum.
3. Lock ephemeris version, ayanamsha, node type, house system and calculation flags per case.
4. Test sidereal longitudes and ascendant against trusted software over dates, latitudes and edge cases.
5. Test D2, D9, D10 and D24 mapping conventions independently. Divisional chart conventions vary; document the selected convention.
6. Do not activate prediction execution until the astronomical layer passes agreed tolerances.

## Windows packaging outline

1. `cd frontend && npm ci && npm run build`.
2. Build backend sidecar in a pinned Windows build environment (PyInstaller or equivalent).
3. Configure desktop shell to launch the local API, wait for `/api/health`, then open the bundled UI.
4. Package database migration and backup routines.
5. Sign installer and executable; test clean install, upgrade, rollback, offline use and uninstall.
