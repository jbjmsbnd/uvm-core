@echo off
setlocal
if not exist ".venv\Scripts\python.exe" (
    echo venv not found. Create it first.
    exit /b 1
)
.venv\Scripts\python.exe %*
