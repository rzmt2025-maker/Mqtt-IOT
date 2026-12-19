from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import uuid

app = Flask(__name__)

CORS(app)

# Temporary capture job storage
capture_jobs = {}


@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "company": "RZMT",
        "service": "IoT Communication API",
        "status": "Online",
        "version": "1.0"
    })


@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    })


@app.route("/api/capture", methods=["POST"])
def capture():

    data = request.get_json(silent=True) or {}

    device_id = data.get("device_id")

    if not device_id:
        return jsonify({
            "status": "error",
            "message": "Device ID is required"
        }), 400

    job_id = str(uuid.uuid4())

    capture_jobs[job_id] = {
        "device_id": device_id,
        "status": "pending",
        "image_url": None,
        "created_at": datetime.utcnow().isoformat()
    }

    return jsonify({
        "status": "accepted",
        "message": "Capture request received",
        "job_id": job_id,
        "device_id": device_id
    }), 202


@app.route("/api/status/<job_id>", methods=["GET"])
def get_status(job_id):

    job = capture_jobs.get(job_id)

    if not job:
        return jsonify({
            "status": "error",
            "message": "Job not found"
        }), 404

    return jsonify(job)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )