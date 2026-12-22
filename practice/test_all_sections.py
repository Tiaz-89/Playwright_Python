from playwright.sync_api import sync_playwright, expect
import pytest, json, logging
from pathlib import Path
from pages.login_page import LoginPage
from utils.api_helpers import post_api_response

@pytest.mark.parametrize("username,password,expected_msg",
[("tomsmith","SuperSecretPassword!","logged into"),
("wronguser","SuperSecretPassword!","invalid"),
("tomsmith","wrongpassword","invalid")],
ids=["Valid_Credentials","Invalid_Username","Invalid_Password"])

def test_task_1(username,password,expected_msg):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        page.locator("#username").fill(username)
        page.locator("#password").fill(password)
        page.get_by_role("button",name = "Login").click()
        expect(page.locator("#flash")).to_contain_text(expected_msg)
        browser.close()


def handle_dialog(dialog):
    dialog.accept()

def test_task_2(page):
    url = "https://the-internet.herokuapp.com"
    page.goto(url)
    page.get_by_text("JavaScript Alerts").click()
    page.once("dialog",handle_dialog)
    page.get_by_role("button",name = "Click for JS Alert").click()
    expect(page.get_by_text("You successfully clicked an alert")).to_be_visible()

    page.goto(url)
    page.get_by_text("Multiple Windows").click()

    with page.expect_popup() as new_page_info:
        page.get_by_text("Click Here").click()

    new_page = new_page_info.value

    expect(new_page.get_by_text("New Window")).to_be_visible()


logger = logging.getLogger()
json_path = Path(__file__).resolve().parent.parent /"test_data" /"login_data.json"

with open (json_path,"r") as file:
    data=json.load(file)

@pytest.mark.parametrize("username,password,expected_msg",
[(data["valid_login"]["username"],data["valid_login"]["password"],data["valid_login"]["expected"]),
(data["invalid_username"]["username"],data["invalid_username"]["password"],data["invalid_username"]["expected"]),
(data["invalid_password"]["username"],data["invalid_password"]["password"],data["invalid_password"]["expected"])],
ids=["valid_login","invalid_username","invalid_password"])

def test_task_3(login_page, username, password, expected_msg):

    log_in = LoginPage(login_page)
    log_in.login(username,password)
    logger.info("Login action completed")
    expect(login_page.locator("#flash")).to_contain_text(expected_msg)  
    data = {
    "username": "emilys",
    "password": "emilyspass"
}

test_data_path = Path(__file__).resolve().parent.parent /"test_data" /"api_test_data.json"

with open (test_data_path,"r") as file:
    test_data=json.load(file)

def test_api_framework(api_request,login_page):
    data = {
    "username": "emilys",
    "password": "emilyspass"
    }       

    response = api_request.post("https://dummyjson.com/auth/login", data = data)

    assert response.status == 200

    token = response.json()["accessToken"]

    assert token is not None
    assert token != ""

    protected_api_response = api_request.get("https://dummyjson.com/auth/me", 
                                             headers={"Authorization":f"Bearer {token}"})

    assert protected_api_response.status == 200

    assert protected_api_response.json()["username"] == data["username"]

    log_in = LoginPage(login_page)
    log_in.login("tomsmith","SuperSecretPassword!")

    expect(login_page.get_by_text("Welcome to the Secure Area")).to_be_visible()

    # post_response = post_api_response(api_request,"https://jsonplaceholder.typicode.com/posts", data=test_data)
    
    # assert post_response.status == 201

    # assert post_response.json()["post"]["title"] == test_data["post"]["title"]
    # assert post_response.json()["post"]["userId"] == test_data["post"]["userId"]






