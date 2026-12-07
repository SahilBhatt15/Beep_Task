"""Small HTTP API over the job feed. Run: python app.py  (or: gunicorn app:app)"""
import os

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json")
JOBS = load(DATA_PATH)

app = Flask(__name__)


@app.get("/")
def health():
    return jsonify({"status": "ok", "jobs_loaded": len(JOBS)})


@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").strip().lower() not in ("false", "0", "no")
    results = search(
        JOBS,
        city=request.args.get("city") or None,
        role_contains=request.args.get("q") or None,
        fresher_only=fresher_only,
    )
    return jsonify({"count": len(results), "jobs": results})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
