"""Page Object for the GradeBook student page — Lab 13, Task 2.

Encapsulates locators and interactions so tests read as business actions.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class StudentPage:
    NAME_INPUT = (By.ID, "name-input")
    ROLL_INPUT = (By.ID, "roll-input")
    ADD_BTN = (By.ID, "add-btn")
    FORM_ERROR = (By.ID, "form-error")
    FORM_NOTICE = (By.ID, "form-notice")
    SCORE_ROLL_INPUT = (By.ID, "score-roll-input")
    SCORE_INPUT = (By.ID, "score-input")
    SCORE_ADD_BTN = (By.ID, "score-add-btn")
    SCORE_MESSAGE = (By.ID, "score-message")
    ROSTER_BODY = (By.ID, "roster-body")

    def __init__(self, driver, timeout=5):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)
        self.wait.until(EC.presence_of_element_located(self.NAME_INPUT))
        return self

    # -- actions ---------------------------------------------------------------
    def add_student(self, name, roll_no):
        self.driver.find_element(*self.NAME_INPUT).clear()
        self.driver.find_element(*self.NAME_INPUT).send_keys(name)
        self.driver.find_element(*self.ROLL_INPUT).clear()
        self.driver.find_element(*self.ROLL_INPUT).send_keys(str(roll_no))
        self.driver.find_element(*self.ADD_BTN).click()

    def add_score(self, roll_no, score):
        self.driver.find_element(*self.SCORE_ROLL_INPUT).clear()
        self.driver.find_element(*self.SCORE_ROLL_INPUT).send_keys(str(roll_no))
        self.driver.find_element(*self.SCORE_INPUT).clear()
        self.driver.find_element(*self.SCORE_INPUT).send_keys(str(score))
        self.driver.find_element(*self.SCORE_ADD_BTN).click()

    # -- observations -----------------------------------------------------------
    def student_row_text(self, roll_no):
        row = self.wait.until(EC.presence_of_element_located((By.ID, f"row-{roll_no}")))
        return row.text

    def get_average_display(self, roll_no):
        row = self.wait.until(EC.presence_of_element_located((By.ID, f"row-{roll_no}")))
        return row.find_element(By.CLASS_NAME, "avg-cell").text

    def get_grade_display(self, roll_no):
        row = self.wait.until(EC.presence_of_element_located((By.ID, f"row-{roll_no}")))
        return row.find_element(By.CLASS_NAME, "grade-cell").text

    def form_error_text(self):
        el = self.wait.until(EC.visibility_of_element_located(self.FORM_ERROR))
        return el.text

    def score_message_text(self):
        el = self.wait.until(EC.visibility_of_element_located(self.SCORE_MESSAGE))
        return el.text

    def api_call_count(self):
        return self.driver.execute_script("return window.apiCallCount || 0")

    def row_exists(self, roll_no):
        return len(self.driver.find_elements(By.ID, f"row-{roll_no}")) > 0
