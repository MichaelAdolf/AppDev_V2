#!/usr/bin/env bash
set -euo pipefail

APP_VERSION="3.2.0"
mkdir -p /share/stockmind
OPTIONS_FILE="/data/options.json"

export SMTP_HOST="${SMTP_HOST:-}"
export SMTP_PORT="${SMTP_PORT:-587}"
export SMTP_USER="${SMTP_USER:-}"
export SMTP_PASS="${SMTP_PASS:-}"
export SMTP_TO="${SMTP_TO:-}"
export SMTP_FROM="${SMTP_FROM:-}"

if [ -f "$OPTIONS_FILE" ]; then
    echo "Loading StockMind add-on options from ${OPTIONS_FILE}"
    eval "$(python - <<'PYOPTIONS'
import json
import shlex
with open('/data/options.json', 'r', encoding='utf-8') as handle:
    options = json.load(handle)
mapping = {
    'SMTP_HOST': options.get('smtp_host', ''),
    'SMTP_PORT': options.get('smtp_port', 587),
    'SMTP_USER': options.get('smtp_user', ''),
    'SMTP_PASS': options.get('smtp_pass', ''),
    'SMTP_TO': options.get('smtp_to', ''),
    'SMTP_FROM': options.get('smtp_from', ''),
}
for key, value in mapping.items():
    print(f'export {key}={shlex.quote(str(value))}')
PYOPTIONS
)"
else
    echo "WARNING: ${OPTIONS_FILE} not found. SMTP values can only come from existing environment variables."
fi

if [ -z "${SMTP_FROM}" ] && [ -n "${SMTP_USER}" ]; then
    export SMTP_FROM="${SMTP_USER}"
fi

export STOCKMIND_DB_PATH="${STOCKMIND_DB_PATH:-/share/stockmind/stockmind.db}"

echo "Starting StockMind ${APP_VERSION}"
echo "Database path: ${STOCKMIND_DB_PATH}"
echo "SMTP_HOST=${SMTP_HOST:-<missing>}"
echo "SMTP_PORT=${SMTP_PORT:-<missing>}"
[ -n "${SMTP_USER}" ] && echo "SMTP_USER=<configured>" || echo "SMTP_USER=<missing>"
[ -n "${SMTP_PASS}" ] && echo "SMTP_PASS=<configured>" || echo "SMTP_PASS=<missing>"
[ -n "${SMTP_TO}" ] && echo "SMTP_TO=<configured>" || echo "SMTP_TO=<missing>"
[ -n "${SMTP_FROM}" ] && echo "SMTP_FROM=<configured>" || echo "SMTP_FROM=<missing>"

uvicorn api.stockmind_api:app --host 0.0.0.0 --port 8000 &
API_PID=$!
streamlit run ui/streamlit_app.py --server.address 0.0.0.0 --server.port 8501 &
STREAMLIT_PID=$!

cleanup() {
    echo "Stopping StockMind ${APP_VERSION}"
    kill "$API_PID" "$STREAMLIT_PID" 2>/dev/null || true
    wait "$API_PID" "$STREAMLIT_PID" 2>/dev/null || true
}
trap cleanup INT TERM EXIT
wait -n "$API_PID" "$STREAMLIT_PID"
