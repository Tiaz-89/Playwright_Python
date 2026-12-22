from playwright.sync_api import sync_playwright, expect

def test_dropdown():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/dropdown")
        print(page.title())
        page.locator("#dropdown").select_option(label = "Option 1")
        expect(page.locator("#dropdown")).to_have_value("1")
        page.locator("#dropdown").select_option("Option 2")
        expect(page.locator("#dropdown")).to_have_value("2")
        browser.close()


def handler_dialog(dialog):
    print(dialog.message)
    dialog.accept()

def handler_dialog_confirm(dialog):
    print(dialog.message)
    dialog.dismiss()

def handler_dialog_prompt(dialog):
    print(dialog.message)
    dialog.accept(prompt_text="Playwright Regression Test")

def test_web_application_regression():
    with sync_playwright() as p:

        # part 1
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        print(page.title())
        page.get_by_label("Username").fill("tomsmith")
        page.get_by_label("Password").fill("SuperSecretPassword!")
        expect(page.get_by_label("Password")).to_have_attribute("type","password")
        page.get_by_role("button", name="Login").click()
        expect(page.get_by_text("You logged into a secure area!")).to_be_visible()
        assert "/secure" in page.url
        print(page.url)

        # part 2
        page.goto("https://the-internet.herokuapp.com/checkboxes")
        assert 2 == page.locator('input[type=checkbox]').count()
        page.locator('input[type=checkbox]').nth(0).check()
        expect(page.locator('input[type=checkbox]').nth(0)).to_be_checked()
        page.locator('input[type=checkbox]').nth(1).uncheck()
        expect(page.locator('input[type=checkbox]').nth(1)).not_to_be_checked()

        # part 3
        page.goto("https://the-internet.herokuapp.com/dropdown")
        page.locator("#dropdown").select_option(label="Option 1")
        expect(page.locator("#dropdown")).to_have_value("1")
        page.locator("#dropdown").select_option("2")
        expect(page.locator("#dropdown")).to_have_value("2")

        # part 4
        page.goto("https://the-internet.herokuapp.com/dynamic_controls")
        page.get_by_role("button",name="Remove").click()
        page.locator("#loading").wait_for(state="hidden")
        expect(page.locator("#checkbox input")).to_be_hidden()

        # part 5
        page.once("dialog",handler_dialog)
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")
        page.get_by_text("Click for JS Alert").click()
        expect(page.get_by_text("You successfully clicked an alert")).to_be_visible()

        # part 6
        page.once("dialog",handler_dialog_confirm)
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")
        page.get_by_text("Click for JS Confirm").click()
        expect(page.get_by_text("You clicked: Cancel")).to_be_visible()  

        # part 7
        page.once("dialog",handler_dialog_prompt)
        page.goto("https://the-internet.herokuapp.com/javascript_alerts")
        page.get_by_text("Click for JS Prompt").click()
        expect(page.get_by_text("You entered: Playwright Regression Test")).to_be_visible()  

        # part 8
        page.goto("https://the-internet.herokuapp.com/windows")
        print(page.title())
        with page.expect_popup() as new_page_info:
            page.get_by_text("Click Here").click()
        
        new_page = new_page_info.value
        print(new_page.title())
        print(new_page.url)
        expect(new_page.get_by_text("New Window")).to_be_visible()
        print(page.url)

        browser.close()

def test_hover():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/hovers")
        page.locator('img[alt = "User Avatar"]').nth(0).hover()
        expect (page.get_by_text("name: user1")).to_be_visible()
        browser.close()

def test_hover_dblclick(page):
    page.goto("https://testpages.eviltester.com/styled/events/javascript-events.html")
    page.get_by_role("button", name = "OnDoubleClick").dblclick()
    expect(page.get_by_text("OnDoubleClick")).to_be_visible()

def test_hover_right(page):
    page.goto("https://the-internet.herokuapp.com/context_menu")
    page.once("dialog",handler_dialog)
    page.locator("#hot-spot").click(button="right")

def test_window_popup(page):
    page.goto("https://testpages.eviltester.com/styled/windows-test.html")

    with page.expect_popup() as new_page_info:
        page.get_by_text("Window with name in new tab").click()

    new_page = new_page_info.value
    print(new_page.url)
    expect(new_page.get_by_text("Linked Page with Window Name")).to_be_visible()


def test_multi_context(browser):
    context = browser.new_context()

    page1 = context.new_page()
    page2 = context.new_page()
    page3 = context.new_page()

    page1.goto("https://example.com")
    page2.goto("https://python.org")
    page3.goto("https://www.wikipedia.org")

    print(context.pages)

    print(len(context.pages))

    print(context.pages[1].url)

    context.close()