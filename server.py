from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

HTML = Path(__file__).resolve().parent / "web" / "index.html"
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            data, kind, status = HTML.read_bytes(), "text/html; charset=utf-8", 200
        elif path == "/healthz":
            data, kind, status = b'{"status":"ok","mode":"preview"}', "application/json", 200
        else:
            data, kind, status = b"Not found", "text/plain", 404
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    ThreadingHTTPServer((os.getenv("AGENTOS_HOST", "127.0.0.1"), int(os.getenv("AGENTOS_PORT", "8080"))), Handler).serve_forever()
