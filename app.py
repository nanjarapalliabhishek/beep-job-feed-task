
from pathlib import Path

from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)

# Load job data using an absolute path
BASE_DIR = Path(__file__).resolve().parent
JOBS = load(str(BASE_DIR / "data" / "jobs.json"))


# Homepage
@app.get("/")
def home():
    return jsonify({
        "message": "Welcome to Job Feed API!",
        "status": "running",
        "endpoints": {
            "jobs": "/jobs",
            "search_by_city": "/jobs?city=Hyderabad",
            "search_by_role": "/jobs?q=Python"
        }
    })


# Get and filter jobs
@app.get("/jobs")
def jobs():
    fresher = (
        request.args.get("fresher_only", "true").lower() != "false"
    )

    results = search(
        JOBS,
        city=request.args.get("city"),
        role_contains=request.args.get("q"),
        fresher_only=fresher
    )

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)
