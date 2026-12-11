from flask import Flask, request, jsonify
import logging
import os
import sqlite3

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler("/app/logs/security.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("security")

DB = "/app/data/lab.db"


def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT,
                role TEXT
            )
        """)

        conn.execute("DELETE FROM users")

        conn.executemany(
            "INSERT INTO users VALUES (?, ?, ?)",
            [
                (1, "demo_user", "user"),
                (2, "demo_admin", "admin")
            ]
        )


@app.before_request
def log_request():
    logger.info(
        "REQUEST method=%s path=%s source=%s",
        request.method,
        request.path,
        request.remote_addr
    )


@app.route("/")
def index():
    return jsonify({
        "service": "Pentest Laboratory",
        "environment": "Educational",
        "version": "1.0"
    })


@app.route("/health")
def health():
    return jsonify({"status": "running"})


@app.route("/search")
def search():
    username = request.args.get("username", "")

    if not username.isalnum():
        logger.warning("INPUT_VALIDATION_FAILED")
        return jsonify({"error": "Invalid input"}), 400

    with sqlite3.connect(DB) as conn:
        rows = conn.execute(
            "SELECT username, role FROM users WHERE username = ?",
            (username,)
        ).fetchall()

    return jsonify({"results": rows})


@app.route("/demo/config")
def demo_config():
    logger.warning("DEMO_CONFIGURATION_ACCESSED")

    return jsonify({
        "environment": "laboratory",
        "debug_configuration": True,
        "authentication_required": False,
        "data_classification": "synthetic"
    })


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    if data.get("username") == "demo_user" and \
       data.get("password") == "lab-demo-only":

        logger.info("LOGIN_SUCCESS demo_user")
        return jsonify({"status": "success"})

    logger.warning("LOGIN_FAILED")
    return jsonify({"error": "Authentication failed"}), 401


@app.route("/security/status")
def security_status():
    return jsonify({
        "process_uid": os.getuid(),
        "database": "SQLite",
        "logging": True,
        "environment": "isolated_lab"
    })


if __name__ == "__main__":
    init_db()

    logger.info("LAB_TARGET_STARTED")

    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False
    )
