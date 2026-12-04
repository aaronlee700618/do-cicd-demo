"""DevOps 系列示範用的小網站：不用任何套件，Cloud Run 會給 PORT 環境變數。"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = os.environ.get("APP_VERSION", "v1")


def message(version: str = VERSION) -> str:
    return f"Hello from do-cicd-demo ({version}), built by Cloud Build"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = (message() + "\n").encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    HTTPServer(("", port), Handler).serve_forever()
