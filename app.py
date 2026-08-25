from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route("/")
def home():
    return "Intentional failure for canary test", 500

@app.route("/health")
def health():
    return jsonify(status="ok"), 200

@app.route("/error")
def error():
    return jsonify(error="intentional test error"), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)