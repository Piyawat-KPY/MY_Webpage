#!/usr/bin/env python3
import json
import os
import sys
import urllib.parse
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def calculate(params):
    x = int(params["x"][0])
    y = int(params["y"][0])
    file_count = sum(path.is_file() for path in PROJECT_ROOT.iterdir())
    return {"x": x, "y": y, "total": x + y, "file_count": file_count}


def respond(data):
    print("Content-Type: application/json; charset=utf-8")
    print()
    print(json.dumps(data, ensure_ascii=False))


if "REQUEST_METHOD" in os.environ:
    method = os.environ["REQUEST_METHOD"].upper()
    if method == "POST":
        content_length = int(os.environ.get("CONTENT_LENGTH", "0"))
        encoded_params = sys.stdin.read(content_length)
    else:
        encoded_params = os.environ.get("QUERY_STRING", "")

    respond(calculate(urllib.parse.parse_qs(encoded_params)))
else:
    class ProcessHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

        def do_POST(self):
            content_length = int(self.headers["Content-Length"])
            encoded_params = self.rfile.read(content_length).decode("utf-8")
            data = calculate(urllib.parse.parse_qs(encoded_params))
            response = json.dumps(data).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            self.wfile.write(response)

    server = HTTPServer(("127.0.0.1", 0), ProcessHandler)
    print(f"Serving cgi.html at http://127.0.0.1:{server.server_port}/cgi.html")
    server.serve_forever()