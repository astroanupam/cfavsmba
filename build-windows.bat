@echo off
setlocal
cd /d "%~dp0"
echo ===============================================
echo ASTROSENSE Career Intelligence - Windows Build
echo ===============================================
where python >nul 2>nul || (echo Python 3.11+ is required.& exit /b 1)
where node >nul 2>nul || (echo Node.js 20+ is required.& exit /b 1)
python -m pip install --upgrade pip
if errorlevel 1 exit /b 1
python -m pip install -r backend\requirements.txt pyinstaller
if errorlevel 1 exit /b 1
pyinstaller --noconfirm --clean --onefile --name astrosense-api --paths backend --collect-all uvicorn --collect-all fastapi --collect-all sqlalchemy --hidden-import=app.engine.rules --hidden-import=app.engine.scoring --distpath backend\dist --workpath backend\build\pyinstaller --specpath backend\build backend\run_server.py
if errorlevel 1 exit /b 1
cd frontend
call npm install
if errorlevel 1 exit /b 1
call npm run desktop:dist
if errorlevel 1 exit /b 1
echo.
echo Build complete. Installer is in frontend\release\
endlocal
