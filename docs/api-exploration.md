# API Exploration — GradeBook REST API (Lab 12, Task 2)

Exploration performed **before** writing the automated tests, against a live server
(`PORT=8123 python3 src/api/app.py`, then closed). Full raw log: `reports/lab12-curl-session.txt`.
Manual test-design notes (status/schema/content per endpoint) are the basis of `tests/test_api_*.py`.

**Method per request:** HTTP method, path, body → status line + response body.

## Positive path

| # | Request | Status | Response |
|---|---------|--------|----------|
| 1 | `POST /students {"name":"Ayesha Khan","roll_no":101}` | 201 | `{"average":0.0,"name":"Ayesha Khan","roll_no":101}` |
| 2 | `POST /students/101/scores {"score":80}` | 201 | `{"average":80.0,"roll_no":101,"score":80}` |
| 3 | `POST /students/101/scores {"score":90}` | 201 | `{"average":85.0,"roll_no":101,"score":90}` |
| 4 | `GET /students/101/average` | 200 | `{"average":85.0,"roll_no":101}` |
| 5 | `GET /students/101` | 200 | `{"average":85.0,"name":"Ayesha Khan","roll_no":101}` |
| 6 | `GET /students` | 200 | `[{"average":85.0,"name":"Ayesha Khan","roll_no":101}]` |

## Deliberately invalid requests (expect rejection, verify no silent acceptance)

| # | Request | Status | Response |
|---|---------|--------|----------|
| 7 | `POST /students/999/scores {"score":50}` | 404 | `{"error":"unknown roll number 999"}` |
| 8 | `POST /students/101/scores {"score":-1}` | 400 | `{"error":"score must be between 0 and 100 inclusive"}` |
| 9 | `POST /students/101/scores {"score":101}` | 400 | `{"error":"score must be between 0 and 100 inclusive"}` |
| 10 | `POST /students {"roll_no":102}` (missing name) | 400 | `{"error":"name must be a non-empty string"}` |
| 11 | `POST /students {"name":"Dup","roll_no":101}` (duplicate) | 409 | `{"error":"a student with roll number 101 already exists"}` |
| 12 | `POST /students/101/scores` with body `not-json` | 400 | `{"error":"request body must be a JSON object"}` |

**Surprises / defects noted:** none. Status codes, error body shape (`{"error": …}`) and the
3-key student object (`name`, `roll_no`, `average`) all behave as designed; duplicate roll_no is
reported as **409 Conflict** (REST-precise choice; the Python track manual does not fix this case —
documented here and asserted in the automated tests).

**Boundary observations for automation:** score −1 / 101 are the BVA edges around [0, 100];
the 6-score limit (REQ-5) needs a 7th-score case — covered in `test_api_students.py`
(`test_seventh_score_rejected`), which reuses the Lab 6 fix (issue #12).

## Appendix — verbatim session (selected)

```
+ B=http://127.0.0.1:8123
HTTP/1.1 201 CREATED
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 51
Connection: close

{"average":0.0,"name":"Ayesha Khan","roll_no":101}
+ echo

+ echo

HTTP/1.1 201 CREATED
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 42
Connection: close

{"average":80.0,"roll_no":101,"score":80}
+ echo

+ echo

HTTP/1.1 201 CREATED
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 42
Connection: close

{"average":85.0,"roll_no":101,"score":90}
+ echo

+ echo

HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 31
Connection: close

{"average":85.0,"roll_no":101}
+ echo

+ echo

HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 52
Connection: close

{"average":85.0,"name":"Ayesha Khan","roll_no":101}
+ echo

+ echo

HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 54
Connection: close

[{"average":85.0,"name":"Ayesha Khan","roll_no":101}]
+ echo

+ echo

HTTP/1.1 404 NOT FOUND
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 36
Connection: close

{"error":"unknown roll number 999"}
+ echo

+ echo

HTTP/1.1 400 BAD REQUEST
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 54
Connection: close

{"error":"score must be between 0 and 100 inclusive"}
+ echo

+ echo

HTTP/1.1 400 BAD REQUEST
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 54
Connection: close

{"error":"score must be between 0 and 100 inclusive"}
+ echo

+ echo

HTTP/1.1 400 BAD REQUEST
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 44
Connection: close

{"error":"name must be a non-empty string"}
+ echo

+ echo

HTTP/1.1 409 CONFLICT
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 58
Connection: close

{"error":"a student with roll number 101 already exists"}
+ echo

+ echo

HTTP/1.1 400 BAD REQUEST
Server: Werkzeug/3.1.9 Python/3.11.2
Date: Sat, 28 Nov 2026 17:23:05 GMT
Content-Type: application/json
Content-Length: 47
Connection: close

{"error":"request body must be a JSON object"}
+ echo

+ echo

```
