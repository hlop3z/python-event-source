from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

STATIC_DIR = Path(__file__).parent / "static"

app = Flask(__name__)


@app.route("/")
def index():
    return send_from_directory(STATIC_DIR, "index.html")


@app.route("/api", methods=["POST"])
def api():
    data = request.get_json()
    return jsonify({"ok": True, "received": data})


def run(host="0.0.0.0", port=5000, debug=True):
    app.run(host=host, port=port, debug=debug)
