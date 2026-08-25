from flask import Flask, jsonify, request
from prometheus_flask_exporter import PrometheusMetrics
import json
import logging
import sys

app = Flask(__name__)
metrics = PrometheusMetrics(app)

# Structured JSON logging
logger = logging.getLogger("capstone-app")
logger.setLevel(logging.INFO)

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter("%(message)s"))

logger.handlers.clear()
logger.addHandler(handler)


@app.after_request
def log_request(response):
    log_entry = {
        "message": "HTTP request",
        "method": request.method,
        "path": request.path,
        "status": response.status_code
    }

    logger.info(json.dumps(log_entry))

    return response


@app.route("/")
def home():
    return "Capstone app is running", 200


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


@app.route("/error")
def error():
    return jsonify(error="intentional test error"), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)