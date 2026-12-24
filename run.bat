@echo off
cd /d "%~dp0"
start "Avito CRM API" uvicorn server:app --host 127.0.0.1 --port 8080
start "Avito CRM Web" python -m http.server 5173
echo CRM: http://127.0.0.1:5173/avito_crm.html
echo API: http://127.0.0.1:8080/api/health
pause
