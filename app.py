
import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Tiny Status Service!",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "tiny-status-service"
    })


@app.route("/ready")
def ready():
    return jsonify({
        "status": "ready",
        "service": "tiny-status-service"
    })


@app.route("/config")
def config():
    return jsonify({
        "service": "tiny-status-service",
        "environment": os.getenv("APP_ENV", "development"),
        "debug": app.debug
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
