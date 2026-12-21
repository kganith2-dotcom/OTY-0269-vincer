@echo off
title FIRELINE AI 360 Launcher
cd /d "%~dp0"
echo Starting FIRELINE AI 360 FastAPI Backend on http://127.0.0.1:8000 ...
start "FIRELINE Backend" cmd /k "python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000"
timeout /t 2 /nobreak >nul
echo Starting FIRELINE AI 360 Vite Frontend on http://127.0.0.1:5173 ...
start "FIRELINE Frontend" cmd /k "cd frontend && npm.cmd run dev -- --host 127.0.0.1 --port 5173"
echo Open http://127.0.0.1:5173 in your browser.
