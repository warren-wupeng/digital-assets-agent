#!/usr/bin/env python3
import json
import os
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ENV_FILE = os.path.join(ROOT_DIR, ".env")


def load_dotenv(path: str) -> None:
    if not os.path.isfile(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[len("export ") :].strip()
            if "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            os.environ.setdefault(k, v)


def main() -> int:
    load_dotenv(ENV_FILE)

    api_key = (
        os.getenv("GOOGLE_API_KEY")
        or os.getenv("GEMINI_API_KEY")
        or os.getenv("GOOGLE_AI_STUDIO_API_KEY")
    )
    if not api_key:
        print(
            "ERROR: missing GOOGLE_API_KEY / GEMINI_API_KEY / GOOGLE_AI_STUDIO_API_KEY in env or .env",
            file=sys.stderr,
        )
        return 1

    endpoint = os.getenv(
        "ENDPOINT",
        "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
    )
    model = os.getenv("MODEL", "gemini-3-flash-preview")

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": "Reply with exactly: OK"}],
    }

    req = Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8", errors="replace")
    except HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"HTTP {e.code} {e.reason}: {body[:2000]}", file=sys.stderr)
        return 2
    except URLError as e:
        print(f"ERROR: request failed: {e}", file=sys.stderr)
        return 3

    try:
        data = json.loads(body)
    except Exception as e:
        print(f"ERROR: non-JSON response: {e}: {body[:2000]}", file=sys.stderr)
        return 4

    if "error" in data:
        print(f"ERROR: {data['error']}", file=sys.stderr)
        return 5

    try:
        text = data["choices"][0]["message"].get("content", "").strip()
    except Exception:
        print("ERROR: unexpected response shape:", json.dumps(data, ensure_ascii=False)[:2000], file=sys.stderr)
        return 6

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
