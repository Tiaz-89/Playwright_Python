from playwright.sync_api import expect
import pytest

# Task 1 — Login and keyboard automation

def test_login_keyboard(page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").click()
    page.keyboard.type("tomsmith")

    page.locator("#password").click()
    page.keyboard.type("SuperSecretPassword!")

    page.keyboard.press("Enter")

    expect(page.get_by_text("You logged into a secure area!")).to_be_visible()
    assert "/secure" in page.url

    page.screenshot(path="Login_success.png")

# Task 2 — Dynamic controls and waits

def test_dynamic_controls(page):
    page.goto("https://the-internet.herokuapp.com/dynamic_controls")
    page.locator("#checkbox input").check()
    expect(page.locator("#checkbox input")).to_be_checked()

    page.get_by_role("button",name="Remove").click()
    page.locator("#loading").wait_for(state="hidden")

    page.get_by_role("button",name="Add").click()
    page.locator("#loading").wait_for(state="hidden")

    expect(page.locator("#checkbox")).to_be_visible()

# Task 3 — JavaScript dialog handling    

def handle_dialog(dialog):
    print(dialog.message)
    dialog.accept()

def test_jsalert(page):
    page.once("dialog",handle_dialog)
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.get_by_role("button",name="Click for JS Alert").click()
    expect(page.get_by_text("You successfully clicked an alert")).to_be_visible

# Task 4 — Multiple tabs and popups

def test_multiple_windows(page):
    page.goto("https://the-internet.herokuapp.com/windows")

    with page.expect_popup() as new_page_info:
        page.get_by_text("Click Here").click()

    new_page = new_page_info.value
    print("\nNew page : ",new_page.url)
    expect(new_page.get_by_text("New Window")).to_be_visible()
    print("OG page : ",page.url)

# Task 5 — Frames and screenshots

def test_frames_screenshots(page):
    page.goto("https://the-internet.herokuapp.com/iframe")
    page.frame_locator("#mce_0_ifr").locator("#tinymce").fill("Learning Playwright Master Challenge")
    expect(page.frame_locator("#mce_0_ifr").locator("#tinymce").get_by_text("Learning Playwright Master Challenge")).to_be_visible()
    page.frame_locator("#mce_0_ifr").locator("#tinymce").screenshot(path="iframe.png")
    print(len(page.frames))

# Task 6 — File upload and download

def test_upload(page):
    page.goto("https://the-internet.herokuapp.com/upload")
    page.locator("#file-upload").set_input_files("C:\\Playwright_Python\\sample.txt")
    page.get_by_role("button", name = "Upload").click()
    expect(page.get_by_text("sample.txt")).to_be_visible()

def test_download(page):
    page.goto("https://the-internet.herokuapp.com/download")

    with page.expect_download() as download_info:
        page.get_by_text("sample.pdf").click()

    download = download_info.value
    download.save_as("C:\\Playwright_Python\\sample.pdf")
    print(download.suggested_filename)

# Task 7 — Mouse actions and browser contexts

def test_hover(page):
    page.goto("https://the-internet.herokuapp.com/hovers")
    page.locator('img[alt="User Avatar"]').nth(0).hover()
    expect(page.get_by_text("name: user1")).to_be_visible()
    page.mouse.move(300,200)

def test_browser(browser):
    context_1 = browser.new_context()
    context_2 = browser.new_context()

    page_1 = context_1.new_page()
    page_2 = context_2.new_page()

    page_1.goto("https://example.com")
    page_2.goto("https://www.python.org")

    print(len(context_1.pages))
    print(len(context_2.pages))

    print(page_1.url)
    print(page_2.url)

    context_1.close()
    context_2.close()


# Revision section 1 - 8

@pytest.mark.parametrize("username, password, expected_result",
                         [("tomsmith","SuperSecretPassword!","You logged into a secure area!"),
                          ("wronguser","SuperSecretPassword!","Your username is invalid!"),
                          ("tomsmith","wrongpassword","Your password is invalid!")],
                          ids=["valid_login","invalid_username","invalid_password"])
def test_revision_login(page,username,password,expected_result):
    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").fill(username)
    page.locator("#password").fill(password)
    page.get_by_role("button",name="Login").click()
    expect(page.locator("#flash")).to_contain_text(expected_result)


def test_revision_dynamic_controls(page):
    page.goto("https://the-internet.herokuapp.com/dynamic_controls")
    page.get_by_role("button",name="Remove").click()
    page.locator("#loading").wait_for(state="hidden")
    expect(page.locator("#checkbox input")).to_be_hidden()
    page.get_by_role("button",name="Add").click()
    page.locator("#loading").wait_for(state="hidden")
    expect(page.locator("#checkbox")).to_be_visible()


def handle_dialog_1(dialog):
    dialog.accept()

def handle_dialog_2(dialog):
    dialog.accept(prompt_text="Playwright")


def test_revision_alerts(page):
    page.once("dialog",handle_dialog_1)
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.get_by_role("button", name="Click for JS Alert").click()
    expect(page.get_by_text("You successfully clicked an alert")).to_be_visible()

    page.once("dialog",handle_dialog_1)
    page.get_by_role("button", name="Click for JS Confirm").click()
    expect(page.get_by_text("You clicked: Ok")).to_be_visible()

    page.once("dialog",handle_dialog_2)
    page.get_by_role("button", name="Click for JS Prompt").click()
    expect(page.get_by_text("You entered: Playwright")).to_be_visible()

def test_revision_multiple_tabs(page):
    page.goto("https://testpages.eviltester.com/styled/windows-test.html")

    with page.expect_popup() as new_page_info:
        page.get_by_text("Window with name in new tab").click()

    new_page = new_page_info.value
    print(new_page.url , new_page.title())
    expect(new_page.get_by_text("Linked Page with Window Name")).to_be_visible()
    assert "https://testpages.eviltester.com/pages/navigation/windows-names/" in page.url

def test_revision_iframe_screenshot(page):
    page.goto("https://the-internet.herokuapp.com/iframe")
    editor = page.frame_locator("#mce_0_ifr").locator("#tinymce")
    editor.fill("Revising Playwright with Python")
    expect(editor).to_have_text("Revising Playwright with Python")
    page.screenshot(path="revision_iframe_full.png",full_page=True)
    editor.screenshot(path="revision_iframe_editor.png")

def test_revision_upload(page):
    page.goto("https://the-internet.herokuapp.com/upload")
    page.locator("#file-upload").set_input_files("C:\\Playwright_Python\\sample.txt")
    page.get_by_role("button",name="Upload").click()
    expect(page.get_by_text("sample.txt")).to_be_visible()

def test_revision_download(page):
    page.goto("https://the-internet.herokuapp.com/download")
    with page.expect_download() as download_info:
        page.get_by_text("demo.txt").click()

    download = download_info.value
    download.save_as("C:\\Playwright_Python\\demo.txt")
    print(download.suggested_filename)

def test_revision_multiple_users(browser):
    context_1 = browser.new_context()
    context_2 = browser.new_context()

    page_1 = context_1.new_page()
    page_2 = context_2.new_page()

    page_1.goto("https://the-internet.herokuapp.com/login")
    page_2.goto("https://the-internet.herokuapp.com/login")

    page_1.locator("#username").fill("tomsmith")
    page_1.locator("#password").fill("SuperSecretPassword!")
    page_1.get_by_role("button",name="Login").click()
    expect(page_1.locator("#flash")).to_contain_text("You logged into a secure area!")

    expect(page_2.get_by_text("Login Page")).to_be_visible()

    context_1.close()
    context_2.close()

@pytest.fixture
def login_page(page):
    print("Opening login page")
    page.goto("https://the-internet.herokuapp.com/login")
    yield page
    print("Closing login page")

@pytest.fixture
def authenticated_page(login_page):
    login_page.locator("#username").fill("tomsmith")
    login_page.locator("#password").fill("SuperSecretPassword!")
    login_page.get_by_role("button",name="Login").click()
    return login_page

def test_revision_fixtures(authenticated_page):
    expect(authenticated_page.locator("#flash")).to_contain_text("You logged into a secure area!")
