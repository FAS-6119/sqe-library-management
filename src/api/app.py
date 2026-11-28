"""GradeBook REST API (Lab 12, Python/Flask track).

Endpoints (REQ-10/REQ-11):
  POST /students                  create student        -> 201 | 400 malformed | 409 duplicate roll_no
  GET  /students                  list all students     -> 200 (list of {name, roll_no, average})
  GET  /students/<roll_no>        student by roll no    -> 200 | 404
  POST /students/<roll_no>/scores record a score        -> 201 | 400 invalid score | 404 unknown
  GET  /students/<roll_no>/average  average for student  -> 200 | 404

Error body shape is always {"error": "message"}.
State is in-memory (case study scope: no DB). GRADEBOOK_SCORE_DELAY_SECONDS adds an artificial
delay to the scores endpoint for the Lab 13 explicit-wait experiment (default 0).
"""

import os
import sys
import threading
import time

from flask import Flask, jsonify, request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # src/
from gradebook.gradebook import MAX_SCORES, Roster, Student  # noqa: E402

app = Flask(__name__)
_lock = threading.Lock()
_roster = Roster()


def reset_store():
    """Test hook: wipe all students (called by the pytest fixture, never via HTTP)."""
    with _lock:
        _roster.students.clear()


def _is_number(value):
    return not isinstance(value, bool) and isinstance(value, (int, float))


def _student_payload(student):
    """Exact 3-key contract object — no internal fields leak (REQ-10 / Lab 12 Task 5)."""
    return {"name": student.name, "roll_no": student.roll_no, "average": student.average()}


def _error(message, status):
    return jsonify({"error": message}), status


@app.errorhandler(404)
def _not_found(_):
    return _error("resource not found", 404)


@app.errorhandler(500)
def _internal(_):
    return _error("internal server error", 500)


@app.route("/students", methods=["POST"])
def create_student():
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return _error("request body must be a JSON object", 400)
    name, roll_no = body.get("name"), body.get("roll_no")
    if not isinstance(name, str) or not name.strip():
        return _error("name must be a non-empty string", 400)
    if isinstance(roll_no, bool) or not isinstance(roll_no, int):
        return _error("roll_no must be an integer", 400)
    if roll_no < 0:
        return _error("roll_no must be non-negative", 400)
    try:
        student = Student(name, roll_no)
    except (ValueError, TypeError) as exc:
        return _error(f"invalid student: {exc}", 400)
    with _lock:
        try:
            _roster.register(student)
        except ValueError:
            return _error(f"a student with roll number {roll_no} already exists", 409)
    return jsonify(_student_payload(student)), 201


@app.route("/students", methods=["GET"])
def list_students():
    with _lock:
        return jsonify([_student_payload(s) for s in _roster.students]), 200


@app.route("/students/<int:roll_no>", methods=["GET"])
def get_student(roll_no):
    with _lock:
        student = _roster.get_by_roll_no(roll_no)
    if student is None:
        return _error(f"unknown roll number {roll_no}", 404)
    return jsonify(_student_payload(student)), 200


@app.route("/students/<int:roll_no>/scores", methods=["POST"])
def add_score(roll_no):
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return _error("request body must be a JSON object", 400)
    score = body.get("score")
    if not _is_number(score):
        return _error("score is required and must be a number", 400)
    with _lock:
        student = _roster.get_by_roll_no(roll_no)
        if student is None:
            return _error(f"unknown roll number {roll_no}", 404)
        try:
            student.add_score(score)
        except (ValueError, TypeError) as exc:
            return _error(str(exc), 400)
    delay = float(os.environ.get("GRADEBOOK_SCORE_DELAY_SECONDS", "0"))
    if delay > 0:
        time.sleep(delay)
    return jsonify({"roll_no": student.roll_no, "score": score, "average": student.average()}), 201


@app.route("/students/<int:roll_no>/average", methods=["GET"])
def get_average(roll_no):
    with _lock:
        student = _roster.get_by_roll_no(roll_no)
    if student is None:
        return _error(f"unknown roll number {roll_no}", 404)
    return jsonify({"roll_no": student.roll_no, "average": student.average()}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
