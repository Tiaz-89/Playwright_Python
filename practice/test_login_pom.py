from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

from playwright.sync_api import expect
import pytest

def test_login(login_page):
    
    expect(login_page.get_by_text("You logged into a secure area!")).to_be_visible()

def test_logout(login_page):
    
    logout_pg = DashboardPage(login_page)
    logout_pg.logout()
    expect(login_page.get_by_text("You logged out of the secure area!")).to_be_visible()


# def test_invalid_username(page):
#     page.goto("https://the-internet.herokuapp.com/login")
#     login_pg = LoginPage(page)
#     login_pg.login("wronguser","SuperSecretPassword!")
#     expect(page.get_by_text("Your username is invalid!")).to_be_visible()

# def test_invalid_password(page):
#     page.goto("https://the-internet.herokuapp.com/login")
#     login_pg = LoginPage(page)
#     login_pg.login("tomsmith","wrongpassword")
#     expect(page.get_by_text("Your password is invalid!")).to_be_visible()

# @pytest.mark.parametrize("username,password,expected_msg",[
#     ("tomsmith","SuperSecretPassword!","You logged into a secure area!"),
#     ("wronguser","SuperSecretPassword!","Your username is invalid!"),
#     ("tomsmith","wrongpassword","Your password is invalid!")],
#     ids=["test_valid_login","test_invalid_user","test_invalid_passsowrd"])
# def test_parametrize(page,username,password,expected_msg):
#     page.goto("https://the-internet.herokuapp.com/login")
#     login_pg = LoginPage(page)
#     login_pg.login(username,password)
#     expect(page.get_by_text(expected_msg)).to_be_visible()