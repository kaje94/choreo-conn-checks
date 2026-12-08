"""Throwaway chat agent that fetches URLs from inside its pod, to probe connectivity."""
import json
import os
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer


def fetch(url: str) -> str:
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            return f"{r.status} {r.read(500).decode(errors='replace')}"
    except Exception as e:  # report any failure as text
        return f"error: {e}"


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._send(200, {"status": "ok"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        req = json.loads(self.rfile.read(length) or b"{}")
        msg = (req.get("message") or "").strip()
        target = os.environ.get("TARGET_URL", "")
        if msg.startswith("fetch "):
            url = msg[len("fetch "):].strip()
        else:
            url = target.rstrip("/") + "/hello" if target else ""
        result = fetch(url) if url else "TARGET_URL unset"
        self._send(200, {"response": f"v1 TARGET_URL={target} url={url} -> {result}",
                         "session_id": req.get("session_id") or "s"})


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
