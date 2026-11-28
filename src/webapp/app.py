"""Web UI launcher — Lab 13.

Serves the static front-end at / and mounts the Lab 12 API on the SAME origin
(no CORS, no localhost coupling — browser uses relative URLs).

    python3 src/webapp/app.py        # http://0.0.0.0:5001
"""

import os
import sys

from flask import send_from_directory

_SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _SRC)

from api.app import app  # noqa: E402  (same Flask app: API + UI on one origin)

_TEMPLATES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")


@app.route("/")
def index():
    return send_from_directory(_TEMPLATES, "index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5001")))
