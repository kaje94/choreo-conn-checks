"""Throwaway HTTP service: GET /?p=/hello fetches TARGET_URL + p from inside the pod."""
import json
import os
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        path = q.get("p", ["/hello"])[0]
        if not path.startswith("/"):
            path = "/" + path
        target = os.environ.get("TARGET_URL", "")
        if target:
            try:
                with urllib.request.urlopen(target.rstrip("/") + path, timeout=10) as r:
                    result = f"{r.status} {r.read(500).decode(errors='replace')}"
            except Exception as e:
                result = f"error: {e}"
        else:
            result = "TARGET_URL unset"
        body = json.dumps({"from": os.environ.get("APP_NAME", "dock"), "target": target, "result": result}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
