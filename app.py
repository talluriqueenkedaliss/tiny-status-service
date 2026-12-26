
import os
import logging
import time
from flask import Flask, jsonify, request, g

app = Flask(__name__)

# Configure logging
logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s %(levelname)s %(message)s"
)

# Log every incoming request
@app.before_request
def before_request():
    g.start_time = time.time()


@app.after_request
def after_request(response):
    duration = time.time() - getattr(g, "start_time", time.time())

    app.logger.info(
        "%s %s - Status: %s - Duration: %.3fs",
        request.method,
        request.path,
        response.status_code,
        duration
    )
    return response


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
    dependency_file = os.getenv(
        "DEPENDENCY_FILE",
        "data/dependency.txt"
    )

    if not os.path.exists(dependency_file):
        return jsonify({
            "status": "not ready",
            "service": "tiny-status-service",
            "reason": "Dependency file not found"
        }), 503

    return jsonify({
        "status": "ready",
        "service": "tiny-status-service"
    }), 200

@app.route("/config")
def config():
    return jsonify({
        "service": "tiny-status-service",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("APP_ENV", "development"),
        "dependency_file": os.getenv("DEPENDENCY_FILE", "data/dependency.txt"),
        "port": int(os.getenv("PORT", 5000)),
        "debug": app.debug
    })


# Handle page not found errors
@app.errorhandler(404)
def not_found(error):
    app.logger.warning("Page not found: %s", request.path)
    return jsonify({
        "error": "Resource not found"
    }), 404


# Handle internal server errors
@app.errorhandler(500)
def internal_error(error):
    app.logger.exception("Internal server error")
    return jsonify({
        "error": "Internal server error"
    }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
