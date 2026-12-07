from pathlib import Path
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
DATA = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

@app.get("/jobs")
def jobs():
    return jsonify(search(load(DATA), request.args.get("city"), request.args.get("q")))
