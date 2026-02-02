#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPORT_PATH="$ROOT_DIR/docs/dernier_rapport.md"

python -m veille.run --config "$ROOT_DIR/config/sources.json" --output "$REPORT_PATH"
python "$ROOT_DIR/scripts/send_report.py" --config "$ROOT_DIR/config/email.json" --report "$REPORT_PATH"
