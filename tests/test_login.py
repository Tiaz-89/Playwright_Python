from pages.login_page import LoginPage
from playwright.sync_api import expect
import pytest

@pytest.mark.parametrize("username,password",
                         [
                          ("wrong_user","secret_sauce"),
                          ("standard_user","wrong_password")
                          ],
                          ids=["invalid_username","invalid_password"]
                         )
def test_invalid_login(page,username,password):
    page.goto("https://www.saucedemo.com/")
    invalid_login = LoginPage(page)

    invalid_login.login(username,password)

    # expect(invalid_login.error_message_locator()).to_be_visible()
    expect(invalid_login.error_message_locator()).to_have_text("Epic sadface: Username and password do not match any user in this service")

@pytest.mark.smoke
def test_valid_login(screenshot_on_failure):
    page = screenshot_on_failure
    page.goto("https://www.saucedemo.com/")
    valid_login = LoginPage(page)
    
    valid_login.login("standard_user","secret_sauce")
    expect(page.locator(".title")).to_have_text("Products!!")