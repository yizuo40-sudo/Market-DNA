"""Append-only local research record store."""
from datetime import datetime, timezone
import hashlib
import json
import os
import threading
import uuid


_lock = threading.Lock()


def append_study(path, report, dataset_sha256, supersedes=None):
    if report.get("schema") != "market-dna-relationship-map/0.2":
        raise ValueError("unsupported study report schema")
    now = datetime.now(timezone.utc).isoformat()
    body = json.dumps(report, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    record = {"schema": "market-dna-learning-record/0.1", "record_id": str(uuid.uuid4()),
              "record_type": "relationship-study", "created_at": now,
              "definition_version": "market-dna-engine/0.2-dev",
              "input_sha256": dataset_sha256, "report_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
              "evidence_status": report.get("evidence_status", "UNKNOWN"),
              "supersedes": supersedes, "report": report,
              "history_policy": "append-only; later corrections must use a new record and reference supersedes"}
    line = json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with _lock:
        with open(path, "a", encoding="utf-8", newline="") as stream:
            stream.write(line)
            stream.flush()
            os.fsync(stream.fileno())
    return {key: record[key] for key in ("record_id", "created_at", "input_sha256", "report_sha256", "evidence_status")}


def read_recent(path, limit=100):
    if limit < 1 or limit > 1000:
        raise ValueError("limit must be between 1 and 1000")
    if not os.path.exists(path):
        return []
    records = []
    with open(path, "r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError("invalid JSONL record at line %d" % line_no) from exc
            if record.get("schema") != "market-dna-learning-record/0.1":
                raise ValueError("unsupported learning record at line %d" % line_no)
            records.append(record)
    return records[-limit:]
