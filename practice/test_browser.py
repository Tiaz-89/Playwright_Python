from playwright.sync_api import sync_playwright, expect

def test_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        # page.goto("https://the-internet.herokuapp.com/checkboxes")
        # print(page.title())
        # assert 2 == page.locator('input[type ="checkbox"]').count()
        # page.locator('input[type ="checkbox"]').nth(0).check()
        # assert True == page.locator('input[type ="checkbox"]').nth(0).is_checked()
        # page.locator('input[type ="checkbox"]').nth(1).check()
        # assert True == page.locator('input[type ="checkbox"]').nth(1).is_checked()
        # browser.close()


        # expect(page.locator("#checkbox")).to_be_visible()
        # page.locator("#checkbox input").check()
        # page.get_by_role("button",name="Remove").click()
        # expect(page.locator("#checkbox")).to_be_hidden()
        # expect(page.get_by_text("It's gone!")).to_be_visible()
        # browser.close()


        page.goto("https://the-internet.herokuapp.com/checkboxes")
        page.locator('input[type="checkbox"]').nth(0).check()
        expect(page.locator('input[type="checkbox"]').nth(0)).to_be_checked()
        expect(page.locator('input[type="checkbox"]').nth(1)).to_be_checked()
        browser.close()

def test_login_message():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        page.get_by_label("Username").fill("tomsmith")
        page.get_by_label("Password").fill("SuperSecretPassword!")
        page.get_by_role("button", name = "Login").click()
        expect(page.get_by_text("You logged into a secure area!")).to_be_visible()
        # assert "/secure" in page.url
        expect(page.locator(".subheader")).to_contain_text("Secure Area")
        browser.close()

def test_loading():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/dynamic_controls")
        page.get_by_role("button", name = "Remove").click()
        page.locator("#loading").wait_for(state="hidden")
        expect(page.locator("#checkbox")).to_be_hidden()
        browser.close()


def handle_dialog(dialog):
     print(dialog.message)
     dialog.accept(prompt_text="Learning Playwright Python")

def test_dialog():
     with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")
        page.on("dialog", handle_dialog)
        page.get_by_role("button",name="Click for JS Prompt").click()
        expect(page.get_by_text("You entered: Learning Playwright Python")).to_be_visible()
        browser.close()

def test_new_tab():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False)
        page=browser.new_page()
        page.goto("https://the-internet.herokuapp.com/windows")

        with page.expect_popup() as new_page_info:
            page.get_by_text("Click Here").click()

        new_page = new_page_info.value
        print(new_page.title())
        # print(new_page.url)
        expect(new_page.get_by_text("New Window")).to_be_visible()
        print(page.url)
        browser.close()

def test_multiple_tab():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/windows")
        print(page.title())
        with page.expect_popup() as new_page_info:
            page.get_by_text("Click Here").click()
        new_page = new_page_info.value
        all_tabs = page.context.pages
        print(len(all_tabs))
        assert 2 == len(all_tabs)
        expect(new_page.get_by_text("New Window")).to_be_visible()
        browser.close()

def test_multiple_contexts():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        
        context_1 = browser.new_context()
        page = context_1.new_page()
        page.goto("https://example.com")
        print(page.title())
        assert "Example Domain" in page.title()

        context_2 = browser.new_context()
        page = context_2.new_page()
        page.goto("https://example.com")
        print(page.title())
        assert "Example Domain" in page.title()    

        context_1.close()
        context_2.close()
        browser.close()

def test_multiple_user_sessions():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context_1 = browser.new_context()
        context_2 = browser.new_context()

        page_1 = context_1.new_page()
        page_2 = context_2.new_page()

        page_1.goto("https://the-internet.herokuapp.com/login")
        page_2.goto("https://the-internet.herokuapp.com/login")

        page_1.get_by_label("Username").fill("tomsmith")
        page_1.get_by_label("Password").fill("SuperSecretPassword!")
        page_1.get_by_role("button", name="Login").click()
        expect(page_1.get_by_text("You logged into a secure area!")).to_be_visible()
        assert "/secure" in page_1.url

        expect(page_2.get_by_text("Login Page")).to_be_visible()
        page_2.get_by_label("Username").fill("tomsmith")
        page_2.get_by_label("Password").fill("SuperSecretPassword!")
        page_2.get_by_role("button", name="Login").click()
        expect(page_2.get_by_text("You logged into a secure area!")).to_be_visible()
        assert "/secure" in page_2.url     

        context_1.close()
        context_2.close()

        browser.close()

def test_fixture(page):
    page.goto("https://example.com")
    expect(page).to_have_title("Example Domain")

def test_screenshot():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        login_button = page.get_by_role("button",name="Login")
        login_button.screenshot(path="login_button.png")
        browser.close()

        # page.screenshot(path = "internet_homepage.png")
        # page.screenshot(path = "internet_fullpage.png",full_page=True)
        # browser.close()

def test_iframe(page):
    page.goto("https://the-internet.herokuapp.com/iframe")
    page.frame_locator("#mce_0_ifr").locator("#tinymce").fill("Learning Playwright with Python")

def test_inspect_frames(page):
    page.goto("https://the-internet.herokuapp.com/iframe")
    # frame = page.frame(name="mce_0_ifr")
    # frame.locator("#tinymce").fill("Learning page.frame with Playwright")
    # expect(frame.locator("#tinymce")).to_have_text("Learning page.frame with Playwright")
    count=0
    for frame in page.frames:
        count+=1
        print(frame.url)
        print(frame.name)
    print("Total frame",count)

def test_upload(page):
    page.goto("https://the-internet.herokuapp.com/upload")
    page.locator("#file-upload").set_input_files("C:\\Playwright_Python\\sample.txt")
    page.get_by_role("button", name="Upload").click()
    expect(page.get_by_text("sample.txt")).to_be_visible()


def test_download(page):
    page.goto("https://the-internet.herokuapp.com/download")

    with page.expect_download() as download_info:
        page.get_by_text("demo.pdf").click()

    download = download_info.value
    download.save_as("C:\\Playwright_Python\\demo.pdf")
    print(download.suggested_filename)

def test_keyboard(page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").click()
    page.keyboard.type("tomsmith")
    page.get_by_label("Password").click()
    page.keyboard.type("SuperSecretPassword!")
    page.keyboard.press("Enter")
    expect (page.get_by_text("You logged into a secure area!")).to_be_visible()

def test_keyboard_shortcut(page):
    page.goto("https://the-internet.herokuapp.com/inputs")
    page.locator('input[type = "number"]').click()
    page.keyboard.type("12345")
    page.keyboard.press("Control+A")
    page.keyboard.type("67890")
    expect(page.locator('input[type = "number"]')).to_have_value("67890")