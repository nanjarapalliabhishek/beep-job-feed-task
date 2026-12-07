from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load("data/jobs.json")

@app.get("/jobs")
def jobs():
    fresher = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(JOBS, city=request.args.get("city"),
                          role_contains=request.args.get("q"), fresher_only=fresher))

if __name__ == "__main__":
    app.run(debug=True)
