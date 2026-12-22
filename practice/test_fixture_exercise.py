import pytest
from playwright.sync_api import expect

@pytest.fixture
def open_python(page):
    page.goto("https://www.python.org")
    return page

@pytest.fixture
def open_wikipedia(page):
    print("Starting test")
    page.goto("https://www.wikipedia.org")
    yield page
    print("Test completed")

def test_python_title(open_python):
    expect(open_python).to_have_title("Welcome to Python.org")


def test_wikipedia_title(open_wikipedia):
    expect(open_wikipedia).to_have_title("Wikipedia")

def test_example_heading(open_example):
    expect(open_example.get_by_text("This domain is for use in documentation examples without needing permission")).to_be_visible()


@pytest.mark.parametrize(
    "username, password, expected_message",
    [("tomsmith","SuperSecretPassword!","You logged into a secure area!"),
     ("wronguser","SuperSecretPassword!","Your username is invalid!"),
     ("tomsmith","12345","Your password is invalid!")],
     ids=["valid_login","invalid_username","invalid_password"]
    )

def test_login_parametrize(page, username, password, expected_message):
    page.goto("https://the-internet.herokuapp.com/login")

    page.locator("#username").fill(username)
    page.locator("#password").fill(password)
    page.get_by_role("button", name="Login").click()

    expect(page.locator("#flash")).to_contain_text(expected_message)

@pytest.fixture
def open_website(page):
    page.goto("https://example.com")
    return page

@pytest.fixture
def verify_website(open_website):
    return open_website

def test_example(verify_website):
    expect(verify_website).to_have_title("Example Domain")

def test_login(login_page):
    login_page.locator("#username").fill("tomsmith")
    login_page.locator("#password").fill("SuperSecretPassword!")
    login_page.get_by_role("button", name="Login").click()
    expect (login_page.get_by_text("You logged into a secure area!")).to_be_visible()

    