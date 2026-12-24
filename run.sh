#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
uvicorn server:app --host 127.0.0.1 --port 8080 &
API_PID=$!
python3 -m http.server 5173 &
WEB_PID=$!
trap "kill $API_PID $WEB_PID 2>/dev/null || true" EXIT
echo "CRM: http://127.0.0.1:5173/avito_crm.html"
echo "API: http://127.0.0.1:8080/api/health"
wait
