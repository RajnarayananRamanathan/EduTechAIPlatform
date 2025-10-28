@echo off
REM EdTech AI Platform - Windows Setup Script

echo 🎓 EdTech AI Platform - Local Setup (Windows)
echo ===============================================
echo.

REM Check Python version
echo 📋 Checking system requirements...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found. Please install Python 3.8 or higher.
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set python_version=%%i
echo ✅ Python found: %python_version%
echo.

REM Navigate to project directory
set PROJECT_DIR=%~dp0
echo 📁 Project directory: %PROJECT_DIR%
cd /d "%PROJECT_DIR%"
echo ✅ In directory: %CD%
echo.

REM Install dependencies
echo 📦 Installing Python dependencies...
echo Installing FastAPI, Uvicorn, and related packages...

python -m pip install --user fastapi uvicorn jinja2 python-multipart
if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies
    echo Please try manually: python -m pip install fastapi uvicorn jinja2 python-multipart
    pause
    exit /b 1
)

echo ✅ Dependencies installed successfully
echo.

REM Show project structure
echo 📂 Project structure:
dir /b
echo.

REM Check for required files
echo 🔍 Checking required files...
if exist "start_server.py" (echo ✅ start_server.py) else (echo ⚠️ start_server.py missing)
if exist "templates\index.html" (echo ✅ templates\index.html) else (echo ⚠️ templates\index.html missing)
if exist "static\style.css" (echo ✅ static\style.css) else (echo ⚠️ static\style.css missing)
if exist "static\app.js" (echo ✅ static\app.js) else (echo ⚠️ static\app.js missing)
echo.

echo 🚀 Ready to start the EdTech AI Platform!
echo ========================================
echo.
echo To start the server, run:
echo   python start_server.py
echo.
echo 📱 After starting, access the platform at:
echo   🌐 Main Interface: http://localhost:8001
echo   📚 API Documentation: http://localhost:8001/docs
echo   📊 Metrics Dashboard: http://localhost:8001/metrics
echo.
echo 🛑 To stop the server: Press Ctrl+C
echo.
echo Ready to launch! 🚀
echo.
pause