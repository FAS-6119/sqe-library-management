"""End-to-end UI journeys — Lab 13, Task 4.

Runs against a REAL HTTP server (src/webapp served by Flask) driving a REAL browser
via Selenium with explicit WebDriverWait — never fixed sleeps.

Sandbox status: this repository is built in an environment with no browser binary, so these
tests SKIP here (with reason) and are expected to run on your machine:
    python3 -m pytest tests/test_ui_journeys.py -v
See docs/selenium-notes.md for the explicit-wait vs sleep() flakiness experiment protocol.
"""

import os
import socket
import subprocess
import sys
import time

import pytest

selenium = pytest.importorskip("selenium")  # skip module cleanly if selenium is absent

from selenium import webdriver  # noqa: E402
from selenium.webdriver.chrome.options import Options  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # repo root
from pages.student_page import StudentPage  # noqa: E402


def _free_port():
    with socket.socket() as s:
        s.bind(("", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="module")
def webapp_url():
    port = _free_port()
    env = dict(os.environ, PORT=str(port), GRADEBOOK_SCORE_DELAY_SECONDS="0")
    proc = subprocess.Popen(
        [sys.executable, "src/webapp/app.py"],
        env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    url = f"http://127.0.0.1:{port}/"
    deadline = time.time() + 20
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.25):
                break
        except OSError:
            time.sleep(0.2)
    else:
        proc.terminate()
        pytest.fail("webapp did not start within 20s")
    yield url
    proc.terminate()
    proc.wait(timeout=10)


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    try:
        d = webdriver.Chrome(options=options)
    except Exception as exc:
        pytest.skip(f"Chrome/WebDriver not available in this environment: {exc}")
    d.set_window_size(1280, 800)
    yield d
    d.quit()


# ---------- Journey 1: add a student, confirm they appear ----------
def test_journey_01_add_student_appears_in_table(driver, webapp_url):
    page = StudentPage(driver).open(webapp_url)
    page.add_student("Ayesha Khan", 101)
    row = page.student_row_text(101)
    assert "Ayesha Khan" in row and "101" in row


# ---------- Journey 2: scores drive a live-updated average ----------
def test_journey_02_scores_update_displayed_average(driver, webapp_url):
    page = StudentPage(driver).open(webapp_url)
    page.add_student("Ayesha Khan", 102)
    page.add_score(102, 80)
    page.add_score(102, 90)
    assert page.get_average_display(102) == "85.0"
    assert page.get_grade_display(102) == "B"  # 85.0 -> B


# ---------- Journey 3: empty name rejected client-side, API NOT called ----------
def test_journey_03_empty_name_blocked_without_api_call(driver, webapp_url):
    page = StudentPage(driver).open(webapp_url)
    calls_before = page.api_call_count()
    page.driver.find_element(*StudentPage.NAME_INPUT).send_keys("")   # leave empty
    page.driver.find_element(*StudentPage.ADD_BTN).click()
    assert "empty" in page.form_error_text().lower()
    assert page.api_call_count() == calls_before, "API must not be called when validation fails"
    assert not page.row_exists(103)


# ---------- Journey 4: 6 scores OK, 7th blocked with a visible message ----------
def test_journey_04_seventh_score_blocked_with_message(driver, webapp_url):
    page = StudentPage(driver).open(webapp_url)
    page.add_student("Ayesha Khan", 104)
    for _ in range(6):
        page.add_score(104, 70)
    assert page.get_average_display(104) == "70.0"
    page.add_score(104, 70)   # the 7th — must be rejected
    assert "at most" in page.score_message_text().lower()
    assert page.get_average_display(104) == "70.0"   # unchanged
