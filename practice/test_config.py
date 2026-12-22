# # import json
# # from pathlib import Path
# from playwright.sync_api import expect

# # base_url=Path(__file__).resolve().parent.parent

# # config_url = base_url / "config" / "config.json"

# # with open (config_url,"r") as f:
# #     data = json.load(f)

# # def test_config():
# #     print(data["qa"]["base_url"])
# #     print(data["staging"]["base_url"])


# def test_environment(app_url):
#     print("url:", app_url)

# # def test_login(page,app_url):
# #     page.goto(app_url+"/login")
# #     expect(page).to_have_title("The Internet")
        
    
# import os
from pages.login_page import LoginPage
from playwright.sync_api import expect

def test_valid_login(page):
    page.goto("https://the-internet.herokuapp.com/login")

    log_in = LoginPage(page)
    log_in.login("tomsmith","SuperSecretPassword!")
    expect(page.locator("#flash")).to_contain_text("You logged into")

def test_invalid_usernam(page):
    page.goto("https://the-internet.herokuapp.com/login")

    log_in = LoginPage(page)
    log_in.login("wronguser","SuperSecretPassword!")
    expect(page.locator("#flash")).to_contain_text("invalid")  

def test_page_title(page):

    page.goto("https://the-internet.herokuapp.com/login")
    
    expect(page).to_have_title("Testing page")

# def test_environment():
#     username = os.environ.get("APP_USERNAME")
#     password = os.environ.get("APP_PASSWORD")

#     print("Username:", username)
#     print("Password available:", password is not None)

# def test_login(page, credentials ):
#     username, password = credentials

# def test_login(page, screenshot_on_failure):
#     page = screenshot_on_failure

#     page.goto("https://the-internet.herokuapp.com/login")

#     log_in = LoginPage(page)
#     # log_in.login(username,password)

#     log_in.login("tomsmith","SuperSecretPassword!")
#     expect(page.locator("#flash")).to_contain_text("You logged into")

# def test_screenshot_failure(screenshot_on_failure):
#     page = screenshot_on_failure

#     page.goto("https://the-internet.herokuapp.com/login")

#     # Intentionally incorrect expected title
#     expect(page).to_have_title("The Internet")