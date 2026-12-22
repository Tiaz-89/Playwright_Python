import json, pytest
from playwright.sync_api import expect
from pathlib import Path

Base_Dir = Path(__file__).resolve().parent.parent

json_path = Base_Dir / "test_data" / "login_data.json"

with open (json_path,"r") as file:
    data = json.load(file)

@pytest.mark.parametrize("username, password, expected_msg",
                         [(data["valid_login"]["username"],data["valid_login"]["password"],data["valid_login"]["expected"]),
                          (data["invalid_username"]["username"],data["invalid_username"]["password"],data["invalid_username"]["expected"]),
                          (data["invalid_password"]["username"],data["invalid_password"]["password"],data["invalid_password"]["expected"])],
                          ids=["valid_login","invalid_username","invalid_password"])

def test_login(page,username,password,expected_msg):
    page.goto("https://the-internet.herokuapp.com/login")

    page.locator("#username").fill(username)
    page.locator("#password").fill(password)
    page.get_by_role("button",name="Login").click()
    expect(page.locator("#flash")).to_contain_text(expected_msg)