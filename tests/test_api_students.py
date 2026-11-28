"""API tests for the GradeBook REST API — Lab 12 (Flask test client, three assertion layers).

Layer 1: status code (+ Content-Type where relevant)
Layer 2: response shape / schema (right keys, no extras)
Layer 3: response content (values)
"""

import pytest

from api import app as api_module


@pytest.fixture
def client():
    api_module.reset_store()
    api_module.app.config.update(TESTING=True)
    with api_module.app.test_client() as c:
        yield c
    api_module.reset_store()


# ---------- positive path (Task 3) ----------

def test_create_student_returns_201_and_contract(client):
    resp = client.post("/students", json={"name": "Ayesha Khan", "roll_no": 101})
    assert resp.status_code == 201                                   # layer 1
    assert resp.content_type.startswith("application/json")          # layer 1
    body = resp.get_json()
    assert set(body) == {"name", "roll_no", "average"}               # layer 2
    assert body == {"name": "Ayesha Khan", "roll_no": 101, "average": 0.0}  # layer 3


def test_get_student_returns_200(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    resp = client.get("/students/101")
    assert resp.status_code == 200
    assert set(resp.get_json()) == {"name", "roll_no", "average"}
    assert resp.get_json()["name"] == "Ali"


def test_add_score_updates_average(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    assert client.post("/students/101/scores", json={"score": 80}).status_code == 201
    resp = client.post("/students/101/scores", json={"score": 90})
    assert resp.status_code == 201
    body = resp.get_json()
    assert body == {"roll_no": 101, "score": 90, "average": 85.0}


def test_get_average_for_existing_student(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    client.post("/students/101/scores", json={"score": 80})
    client.post("/students/101/scores", json={"score": 90})
    resp = client.get("/students/101/average")
    assert resp.status_code == 200
    assert resp.get_json() == {"roll_no": 101, "average": 85.0}


def test_get_average_no_scores_returns_zero(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    resp = client.get("/students/101/average")
    assert resp.status_code == 200
    assert resp.get_json() == {"roll_no": 101, "average": 0.0}


def test_list_students_returns_all(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    client.post("/students", json={"name": "Sara", "roll_no": 102})
    client.post("/students/102/scores", json={"score": 70})
    resp = client.get("/students")
    assert resp.status_code == 200
    body = resp.get_json()
    assert isinstance(body, list) and len(body) == 2
    assert {s["roll_no"] for s in body} == {101, 102}


# ---------- negative & boundary (Task 4) ----------

def test_get_unknown_student_returns_404(client):
    resp = client.get("/students/9999")
    assert resp.status_code == 404
    assert "error" in resp.get_json()


def test_get_average_unknown_student_returns_404(client):
    assert client.get("/students/9999/average").status_code == 404


def test_add_score_unknown_student_returns_404(client):
    resp = client.post("/students/9999/scores", json={"score": 50})
    assert resp.status_code == 404


def test_add_score_boundary_minus_one_and_101_rejected(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    assert client.post("/students/101/scores", json={"score": -1}).status_code == 400
    assert client.post("/students/101/scores", json={"score": 101}).status_code == 400


def test_add_score_boundary_0_and_100_accepted(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    assert client.post("/students/101/scores", json={"score": 0}).status_code == 201
    assert client.post("/students/101/scores", json={"score": 100}).status_code == 201


def test_create_student_missing_name_returns_400(client):
    resp = client.post("/students", json={"roll_no": 102})
    assert resp.status_code == 400
    assert "name" in resp.get_json()["error"].lower()


def test_create_student_invalid_roll_no_type_returns_400(client):
    resp = client.post("/students", json={"name": "Ali", "roll_no": "101"})
    assert resp.status_code == 400


def test_create_student_malformed_json_returns_400(client):
    resp = client.post("/students", data="not-json", content_type="application/json")
    assert resp.status_code == 400
    assert "error" in resp.get_json()


def test_duplicate_roll_no_returns_409(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    resp = client.post("/students", json={"name": "Other", "roll_no": 101})
    assert resp.status_code == 409


def test_seventh_score_rejected(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    for _ in range(6):
        assert client.post("/students/101/scores", json={"score": 70}).status_code == 201
    resp = client.post("/students/101/scores", json={"score": 70})
    assert resp.status_code == 400


def test_add_score_non_numeric_returns_400(client):
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    assert client.post("/students/101/scores", json={"score": "eighty"}).status_code == 400
    assert client.post("/students/101/scores", json={"score": True}).status_code == 400


# ---------- schema & contract (Task 5) ----------

def test_list_students_exact_contract_schema(client):
    """Every element of GET /students has EXACTLY the keys name/roll_no/average."""
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    client.post("/students", json={"name": "Sara", "roll_no": 102})
    client.post("/students/102/scores", json={"score": 70})
    body = client.get("/students").get_json()
    assert isinstance(body, list) and body
    for item in body:
        assert set(item) == {"name", "roll_no", "average"}
        assert isinstance(item["name"], str)
        assert isinstance(item["roll_no"], int)
        assert isinstance(item["average"], (int, float))


def test_unknown_route_returns_json_404(client):
    resp = client.get("/no-such-endpoint")
    assert resp.status_code == 404
    assert "error" in resp.get_json()


def test_create_student_non_object_json_body_returns_400(client):
    resp = client.post("/students", json=[1, 2, 3])
    assert resp.status_code == 400


def test_create_student_invalid_name_pattern_returns_400(client):
    resp = client.post("/students", json={"name": "Ali123", "roll_no": 101})
    assert resp.status_code == 400
    assert "invalid student" in resp.get_json()["error"]


def test_create_student_negative_roll_no_returns_400(client):
    assert client.post("/students", json={"name": "Ali", "roll_no": -3}).status_code == 400


def test_add_score_honours_artificial_delay_env(client, monkeypatch):
    monkeypatch.setenv("GRADEBOOK_SCORE_DELAY_SECONDS", "0.01")
    client.post("/students", json={"name": "Ali", "roll_no": 101})
    assert client.post("/students/101/scores", json={"score": 50}).status_code == 201
