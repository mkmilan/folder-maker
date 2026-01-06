import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import unquote

FOLDERS = ["before", "cut", "machine", "final"]
STATIC_DIR = Path(__file__).parent / "static"


def ensure_digits(value: str, label: str) -> str:
    if not value or not value.isdigit():
        raise ValueError(f"{label} must be digits.")
    return value


def build_structure(base_path: str, dir_name: str, wp_number: str, bs_start: str, bs_count: int) -> str:
    wp_digits = ensure_digits(wp_number, "WP number")
    bs_digits = ensure_digits(bs_start, "BS start")
    wp_folder = f"WP{wp_digits}"
    start_num = int(bs_digits)

    root = os.path.join(base_path, dir_name, wp_folder)
    for folder in FOLDERS:
        target = os.path.join(root, folder)
        os.makedirs(target, exist_ok=True)
        for offset in range(bs_count):
            bs_num = bs_digits if offset == 0 else str(start_num + offset)
            os.makedirs(os.path.join(target, f"BS{bs_num}"), exist_ok=True)

    return root


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, payload: dict) -> None:
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_file(self, path: Path) -> None:
        if not path.exists() or not path.is_file():
            self.send_error(404, "Not Found")
            return
        content = path.read_bytes()
        if path.suffix == ".html":
            content_type = "text/html; charset=utf-8"
        elif path.suffix == ".js":
            content_type = "text/javascript; charset=utf-8"
        elif path.suffix == ".css":
            content_type = "text/css; charset=utf-8"
        else:
            content_type = "application/octet-stream"

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self) -> None:
        if self.path == "/" or self.path == "/index.html":
            self._send_file(STATIC_DIR / "index.html")
            return

        safe_path = unquote(self.path.lstrip("/"))
        if ".." in safe_path or safe_path.startswith("/"):
            self.send_error(400, "Bad Request")
            return

        self._send_file(STATIC_DIR / safe_path)

    def do_POST(self) -> None:
        if self.path != "/create":
            self.send_error(404, "Not Found")
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
            base_path = payload.get("basePath", "").strip()
            dir_name = payload.get("dirName", "").strip()
            wp_number = payload.get("wpNumber", "").strip()
            bs_start = payload.get("bsStart", "").strip()
            bs_count = int(payload.get("bsCount", 0))

            if not base_path:
                raise ValueError("Base path is required.")
            if not dir_name:
                raise ValueError("Directory name is required.")
            if bs_count <= 0:
                raise ValueError("BS count must be a positive integer.")

            root = build_structure(base_path, dir_name, wp_number, bs_start, bs_count)
            self._send_json(200, {"ok": True, "root": root})
        except Exception as exc:
            self._send_json(400, {"ok": False, "error": str(exc)})


def run() -> None:
    server = HTTPServer(("localhost", 8000), Handler)
    print("Open http://localhost:8000 in your browser")
    server.serve_forever()


if __name__ == "__main__":
    run()
