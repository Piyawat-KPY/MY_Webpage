#!/usr/bin/env python3
import json
from http.server import BaseHTTPRequestHandler, HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit


PROJECT_ROOT = Path(__file__).resolve().parent


def get_file_data():
    files = sorted(
        (path.name for path in PROJECT_ROOT.iterdir() if path.is_file()),
        key=str.casefold,
    )
    return {"file_count": len(files), "files": files}


class FileCounterHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    def do_GET(self):
        if urlsplit(self.path).path != "/api/files":
            return super().do_GET()

        response = json.dumps(get_file_data(), ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 0), FileCounterHandler)
    address, port = server.server_address
    print(f"เปิดหน้าเว็บตัวนับไฟล์ที่ http://{address}:{port}/flie_counter.html")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nปิดโปรแกรมตัวนับไฟล์แล้ว")
    finally:
        server.server_close()
