from datetime import datetime, timezone
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from flask import Flask, jsonify, request

app = Flask(__name__)
ctr = Counter("log_attempts", "<opis>", ["found"])

@app.post("/log")
def log_attempt():
    data = request.get_json(silent=True) or {}
    # Tylko metadane próby - usługa log nie dostaje pełnego skrótu, hasła ani dostępu do bazy
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hash_prefix": str(data.get("hash_prefix", ""))[:5],
        "found": bool(data.get("found")),
    }
    print(f"log: {entry}", flush=True)
    ctr.labels(found="true" if entry["found"] else "false").inc()
    return jsonify({"status": "logged"}), 201

@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/metrics")
def metrics():
    return (generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST})
    