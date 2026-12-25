# Windows desktop packaging

This repository now contains a Windows installer build path:

- Electron shell: `frontend/electron/main.cjs`
- Renderer: Vite production build in `frontend/dist`
- API sidecar: PyInstaller one-file executable from `backend/run_server.py`
- Installer: electron-builder NSIS x64 target
- User data: Electron userData `data/astrosense.db`
- API binding: loopback only (`127.0.0.1:8765`)

## Local Windows build

Run `build-windows.bat` from the repository root on Windows 10/11 x64 with Python 3.11+
and Node.js 20+. Output: `frontend/release/ASTROSENSE Career Intelligence Setup 1.0.0.exe`.

## GitHub Actions build

Workflow: `.github/workflows/build-windows.yml`. Push to GitHub, open Actions, select
`Build ASTROSENSE Windows Installer`, and choose Run workflow. Download the generated artifact.

## Release requirements

The installer is currently unsigned. For public distribution, sign the installer and executable
with an organization-controlled code-signing certificate. Test installation, upgrade, uninstall,
Windows Defender reputation, data retention, and clean-machine startup on Windows 10/11.
