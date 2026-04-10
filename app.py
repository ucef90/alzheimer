from __future__ import annotations

import json
from io import StringIO
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd

from alzheimer_app.services import (
    dataset_overview,
    get_feature_schema,
    get_latest_artifact,
    list_model_artifacts,
    predict_records,
)


ROOT = Path(__file__).resolve().parent
WEB_DIR = ROOT / "web"


def _json_response(handler: BaseHTTPRequestHandler, payload: dict, status: int = HTTPStatus.OK) -> None:
    content = json.dumps(payload).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(content)))
    handler.end_headers()
    handler.wfile.write(content)


def _text_response(
    handler: BaseHTTPRequestHandler,
    content: bytes,
    content_type: str,
    status: int = HTTPStatus.OK,
) -> None:
    handler.send_response(status)
    handler.send_header("Content-Type", content_type)
    handler.send_header("Content-Length", str(len(content)))
    handler.end_headers()
    handler.wfile.write(content)


class AlzheimerAppHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        route = parsed.path

        if route == "/":
            self._serve_static("index.html", "text/html; charset=utf-8")
            return
        if route == "/styles.css":
            self._serve_static("styles.css", "text/css; charset=utf-8")
            return
        if route == "/app.js":
            self._serve_static("app.js", "application/javascript; charset=utf-8")
            return
        if route == "/api/overview":
            self._handle_overview()
            return
        if route == "/api/models":
            self._handle_models()
            return
        if route == "/api/schema":
            self._handle_schema()
            return
        if route == "/api/template":
            self._handle_template()
            return

        _json_response(self, {"error": "Route inconnue."}, status=HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/api/predict":
            self._handle_single_prediction()
            return
        if parsed.path == "/api/predict-batch":
            self._handle_batch_prediction()
            return

        _json_response(self, {"error": "Route inconnue."}, status=HTTPStatus.NOT_FOUND)

    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return

    def _serve_static(self, filename: str, content_type: str) -> None:
        asset_path = WEB_DIR / filename
        if not asset_path.exists():
            _json_response(self, {"error": f"Fichier statique introuvable: {filename}"}, status=HTTPStatus.NOT_FOUND)
            return
        _text_response(self, asset_path.read_bytes(), content_type)

    def _read_json_body(self) -> dict:
        content_length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(content_length)
        return json.loads(raw.decode("utf-8")) if raw else {}

    def _handle_overview(self) -> None:
        artifact = get_latest_artifact()
        overview = dataset_overview()
        payload = {
            "artifact": {
                "name": artifact.name,
                "timestamp": artifact.timestamp,
                "metrics": artifact.metrics,
                "model_path": str(artifact.model_path),
                "metadata_path": str(artifact.metadata_path),
            },
            "overview": {
                "x_train_shape": list(overview["x_train_shape"]),
                "x_test_shape": list(overview["x_test_shape"]),
                "y_train_distribution": overview["y_train_distribution"],
                "y_test_distribution": overview["y_test_distribution"],
                "missing_values_train": overview["missing_values_train"],
                "missing_values_test": overview["missing_values_test"],
            },
        }
        _json_response(self, payload)

    def _handle_models(self) -> None:
        payload = {
            "models": [
                {
                    "name": artifact.name,
                    "timestamp": artifact.timestamp,
                    "model_path": str(artifact.model_path),
                    "metadata_path": str(artifact.metadata_path),
                    "metrics": artifact.metrics,
                }
                for artifact in list_model_artifacts()
            ]
        }
        _json_response(self, payload)

    def _handle_schema(self) -> None:
        _json_response(self, {"schema": get_feature_schema()})

    def _handle_template(self) -> None:
        content = ",".join(get_feature_schema()).encode("utf-8")
        _text_response(self, content, "text/csv; charset=utf-8")

    def _handle_single_prediction(self) -> None:
        try:
            payload = self._read_json_body()
            records = pd.DataFrame([payload.get("record", {})])
            result = predict_records(records)
            _json_response(self, {"rows": result.to_dict(orient="records")})
        except Exception as exc:  # noqa: BLE001
            _json_response(self, {"error": str(exc)}, status=HTTPStatus.BAD_REQUEST)

    def _handle_batch_prediction(self) -> None:
        try:
            payload = self._read_json_body()
            csv_text = payload.get("csv_text", "")
            records = pd.read_csv(StringIO(csv_text))
            result = predict_records(records)
            _json_response(
                self,
                {
                    "rows": result.to_dict(orient="records"),
                    "csv": result.to_csv(index=False),
                },
            )
        except Exception as exc:  # noqa: BLE001
            _json_response(self, {"error": str(exc)}, status=HTTPStatus.BAD_REQUEST)


def main() -> None:
    host = "127.0.0.1"
    port = 8501
    server = ThreadingHTTPServer((host, port), AlzheimerAppHandler)
    print(f"Alzheimer ML Studio disponible sur http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
