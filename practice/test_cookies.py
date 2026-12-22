from playwright.sync_api import expect

def test_get_cookies(page):

    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.get_by_role("button",name="Login").click()

    # expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

    # cookies = page.context.cookies()
    # print(cookies)

    # assert cookies!=""

# def test_save_authentication_state(page):

#     page.goto("https://the-internet.herokuapp.com/login")
#     page.locator("#username").fill("tomsmith")
#     page.locator("#password").fill("SuperSecretPassword!")
#     page.get_by_role("button",name="Login").click()

#     expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

#     page.context.storage_state(path="auth.json")

def test_reuse_authentication_state(auth_save,browser):
    context = browser.new_context(storage_state="auth.json")
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/secure")
    expect(page.get_by_role("heading", name = "Secure Area", exact=True)).to_be_visible()
    context.close()


def test_get_local_storage(page):
    page.goto("https://the-internet.herokuapp.com/login")

    d = {"username":"tomsmith","token":"abc123","theme":"dark"}
    for i,j in d.items():
        page.evaluate(f"() => localStorage.setItem('{i}','{j}')")

    page.evaluate("() => localStorage.removeItem('token')")
    username = page.evaluate("() => localStorage.getItem('username')")
    token = page.evaluate("() => localStorage.getItem('token')")
    
    assert username == "tomsmith"
    assert token == None