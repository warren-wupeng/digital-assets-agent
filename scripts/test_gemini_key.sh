#!/usr/bin/env bash
set -euo pipefail

# Minimal Gemini API key test.
# Reads GOOGLE_API_KEY (preferred) or GEMINI_API_KEY from .env if present,
# then calls Gemini API (OpenAI-compatible) /v1/responses.

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="$ROOT_DIR/.env"

if [[ -f "$ENV_FILE" ]]; then
  # shellcheck disable=SC1090
  set -a
  source "$ENV_FILE"
  set +a
fi

API_KEY="${GOOGLE_API_KEY:-${GEMINI_API_KEY:-${GOOGLE_AI_STUDIO_API_KEY:-}}}"
if [[ -z "${API_KEY}" ]]; then
  echo "ERROR: Missing GOOGLE_API_KEY or GEMINI_API_KEY or GOOGLE_AI_STUDIO_API_KEY (expected in .env or env)." >&2
  exit 1
fi

MODEL="${MODEL:-gemini-3-flash-preview}"
ENDPOINT="${ENDPOINT:-https://generativelanguage.googleapis.com/v1beta/openai/chat/completions}"

curl -sS "$ENDPOINT" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{\"model\":\"${MODEL}\",\"messages\":[{\"role\":\"user\",\"content\":\"Reply with exactly: OK\"}]}" \
  | python3 -c 'import json,sys
try:
  data=json.load(sys.stdin)
except Exception as e:
  print("ERROR: Response was not valid JSON:", e, file=sys.stderr)
  sys.exit(2)
if "error" in data:
  print("ERROR:", data["error"], file=sys.stderr)
  sys.exit(3)
try:
  text=data["choices"][0]["message"].get("content", "")
except Exception:
  print("ERROR: Unexpected response shape:", json.dumps(data, ensure_ascii=False)[:2000], file=sys.stderr)
  sys.exit(4)
print(text.strip())'