from pathlib import Path
from playwright.sync_api import expect
from pages.login_page import LoginPage

import logging

parent_path = Path(__file__).resolve().parent.parent

report_path = parent_path /"reports"

log_file = report_path / "automation.log"

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

def test_login(page):
    logger.info("Test execution started")

    page.goto("https://the-internet.herokuapp.com/login")
    logger.info("Login page opened")

    log_in = LoginPage(page)

    log_in.login("tomsmith","SuperSecretPassword!")
    logger.info("Login action completed")

    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")

    logger.info("Login Success")



