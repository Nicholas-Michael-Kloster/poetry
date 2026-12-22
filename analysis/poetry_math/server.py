"""Live HTTP API + Mineral Edition Workbench Server for the Accessible-Volume Poetic Resonance Engine."""

from __future__ import annotations

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from .live_engine import PoeticCorpusEngine


def create_engine_server(
    host: str = "127.0.0.1",
    port: int = 8790,
    repo_root: Path | None = None,
) -> tuple[ThreadingHTTPServer, PoeticCorpusEngine]:
    """Instantiate `PoeticCorpusEngine` over all 1,136 poems and bind loopback HTTP server."""
    root = repo_root or Path(__file__).resolve().parents[2]
    engine = PoeticCorpusEngine(root)
    web_dir = root / "analysis" / "web"

    class EngineHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args: Any) -> None:
            # Quiet structured loopback server
            return

        def _send_json(self, payload: Any, status: int = 200) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _send_html(self, html_bytes: bytes, status: int = 200) -> None:
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html_bytes)))
            self.send_header(
                "Content-Security-Policy",
                "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; "
                "img-src 'self' data: blob:; media-src 'self' blob:; connect-src 'self'; object-src 'none'; base-uri 'self';",
            )
            self.end_headers()
            self.wfile.write(html_bytes)

        def _read_json_body(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0") or "0")
            if length <= 0 or length > 2_000_000:
                return {}
            raw = self.rfile.read(length)
            return json.loads(raw.decode("utf-8"))

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            qs = parse_qs(parsed.query)

            if path in ("/", "/index.html", "/engine", "/engine-workbench.html"):
                wb = web_dir / "engine-workbench.html"
                if wb.exists():
                    self._send_html(wb.read_bytes())
                else:
                    self._send_html((web_dir / "poetry-math-studio.html").read_bytes())
                return

            if path == "/favicon.ico":
                icon = (
                    b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
                    b'<rect width="32" height="32" rx="7" fill="#090B0E"/>'
                    b'<circle cx="16" cy="16" r="10" fill="none" stroke="#D99B26" stroke-width="2.5"/>'
                    b'<circle cx="16" cy="16" r="4" fill="#5DB8D8"/></svg>'
                )
                self.send_response(200)
                self.send_header("Content-Type", "image/svg+xml")
                self.send_header("Content-Length", str(len(icon)))
                self.end_headers()
                self.wfile.write(icon)
                return

            if path == "/poetry-math-studio.html":
                st = web_dir / "poetry-math-studio.html"
                if st.exists():
                    self._send_html(st.read_bytes())
                    return

            if path == "/api/status":
                self._send_json(engine.status())
                return

            if path == "/api/poems":
                book_raw = qs.get("book", [""])[0].strip()
                book_num = int(book_raw) if book_raw.isdigit() else None
                query = qs.get("q", [""])[0]
                sort_by = qs.get("sort", ["uk"])[0]
                self._send_json(engine.catalog(book=book_num, query=query, sort_by=sort_by))
                return

            if path.startswith("/api/poem/"):
                tail = path.rsplit("/", 1)[-1]
                if not tail.isdigit():
                    self._send_json({"error": "Invalid poem ID"}, status=HTTPStatus.BAD_REQUEST)
                    return
                gid = int(tail)
                s_star = float(qs.get("s_star", ["6.8"])[0])
                ml_raw = qs.get("meter_lock", [""])[0].strip()
                ml_val = float(ml_raw) if ml_raw else None
                try:
                    self._send_json(engine.xray_poem(gid, s_star=s_star, meter_lock_override=ml_val))
                except KeyError as exc:
                    self._send_json({"error": str(exc)}, status=HTTPStatus.NOT_FOUND)
                return

            if path == "/api/compare":
                try:
                    id_a = int(qs.get("a", ["1"])[0])
                    id_b = int(qs.get("b", ["2"])[0])
                    self._send_json(engine.compare_poems(id_a, id_b))
                except (KeyError, ValueError) as exc:
                    self._send_json({"error": str(exc)}, status=HTTPStatus.BAD_REQUEST)
                return

            self._send_json({"error": f"Not found: {path}"}, status=HTTPStatus.NOT_FOUND)

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            try:
                body = self._read_json_body()
            except Exception as exc:
                self._send_json({"error": f"Malformed JSON: {exc}"}, status=HTTPStatus.BAD_REQUEST)
                return

            if path == "/api/analyze":
                text = str(body.get("text", ""))
                s_star = float(body.get("s_star", 6.8))
                ml_raw = body.get("meter_lock")
                ml_val = float(ml_raw) if ml_raw is not None else None
                title = str(body.get("title", "Custom Manuscript"))
                collection = str(body.get("collection", "Poetic Resonance Live Studio"))
                self._send_json(
                    engine.xray_text(
                        text,
                        leave_one_out=False,
                        include_neighbors=True,
                        s_star=s_star,
                        meter_lock_override=ml_val,
                        title=title,
                        collection=collection,
                    )
                )
                return

            if path == "/api/bandpass":
                ctx = str(body.get("context_text", ""))
                alpha = float(body.get("alpha", 1.75))
                lam = float(body.get("lam", 0.35))
                tau_max = float(body.get("tau_max", 0.20))
                pool = int(body.get("candidate_pool", 24))
                steps = int(body.get("synthesize_steps", 7))
                self._send_json(
                    engine.solve_live_bandpass(
                        ctx,
                        alpha=alpha,
                        lam=lam,
                        tau_max=tau_max,
                        candidate_pool=pool,
                        synthesize_steps=steps,
                    )
                )
                return

            if path == "/api/chapbook":
                title = str(body.get("title", "Untitled Verse"))
                collection = str(body.get("collection", "Collected Poems (Books I-XVI)"))
                epigraph = str(body.get("epigraph", ""))
                poem_body = str(body.get("body", ""))
                self._send_json(
                    engine.compile_zero_js_chapbook(
                        title=title,
                        collection=collection,
                        epigraph=epigraph,
                        body=poem_body,
                    )
                )
                return

            if path == "/api/yin":
                samples = body.get("samples", [])
                sr = float(body.get("sample_rate", 44100.0))
                if not isinstance(samples, list):
                    self._send_json({"error": "samples must be a list of floats"}, status=HTTPStatus.BAD_REQUEST)
                    return
                self._send_json(engine.rust.detect_pitch_yin(samples[:4096], sample_rate=sr))
                return

            self._send_json({"error": f"Not found: {path}"}, status=HTTPStatus.NOT_FOUND)

    httpd = ThreadingHTTPServer((host, port), EngineHandler)
    return httpd, engine
