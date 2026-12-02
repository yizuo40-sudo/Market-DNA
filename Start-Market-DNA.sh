#!/usr/bin/env sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
PYTHON=${MARKET_DNA_PYTHON:-python3}
if ! command -v "$PYTHON" >/dev/null 2>&1; then
  echo "Python 3.9+ is required. Install it with your Linux distribution's trusted package manager, then run this launcher again." >&2
  exit 1
fi
VERSION=$($PYTHON -c 'import sys; print("%d.%d" % sys.version_info[:2])')
MAJOR=${VERSION%%.*}
MINOR=${VERSION#*.}
if [ "$MAJOR" -lt 3 ] || { [ "$MAJOR" -eq 3 ] && [ "$MINOR" -lt 9 ]; }; then
  echo "Python 3.9+ is required; found $VERSION." >&2
  exit 1
fi
DATA_HOME=${XDG_DATA_HOME:-"$HOME/.local/share"}/market-dna
mkdir -p "$DATA_HOME"
cd "$ROOT"
if "$PYTHON" -c 'import socket; s=socket.socket(); s.settimeout(.25); result=s.connect_ex(("127.0.0.1",8765)); s.close(); raise SystemExit(0 if result == 0 else 1)'; then
  echo "Port 8765 is already in use. Close the existing local service and retry; this launcher will not stop it." >&2
  exit 1
fi
"$PYTHON" -m market_dna workbench --host 127.0.0.1 --port 8765 --store "$DATA_HOME/learning.jsonl" &
SERVER_PID=$!
cleanup() {
  trap - EXIT INT TERM
  kill "$SERVER_PID" 2>/dev/null || true
  wait "$SERVER_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM
URL=http://127.0.0.1:8765/
attempt=0
while [ "$attempt" -lt 40 ]; do
  if ! kill -0 "$SERVER_PID" 2>/dev/null; then
    echo "Market DNA stopped before becoming ready. Check the error above." >&2
    exit 1
  fi
  if "$PYTHON" -c 'import urllib.request; urllib.request.urlopen("http://127.0.0.1:8765/api/health", timeout=1)' >/dev/null 2>&1; then break; fi
  sleep 0.25
  attempt=$((attempt + 1))
done
if [ "$attempt" -ge 40 ]; then
  echo "Market DNA did not become ready within 10 seconds." >&2
  exit 1
fi
if [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ] && command -v xdg-open >/dev/null 2>&1; then
  xdg-open "$URL" >/dev/null 2>&1 &
elif command -v open >/dev/null 2>&1; then
  open "$URL" >/dev/null 2>&1 &
else
  echo "Open this local workbench in your browser: $URL"
fi
wait "$SERVER_PID"
