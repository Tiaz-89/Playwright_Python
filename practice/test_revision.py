from playwright.sync_api import expect

def test_revision_login(page):
    page.goto("https://the-internet.herokuapp.com/login")
    expect(page).to_have_title("The Internet")
    expect(page.locator("#username")).to_be_visible()
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.get_by_role("button",name="Login").click()
    assert "/secure" in page.url
    # expect(page.get_by_role("heading",name="Secure Area", exact=True)).to_be_visible()
    expect(page.get_by_role("heading",name="Secure wrongarea", exact=True)).to_be_visible()
    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")


def test_revision_dropdown(page):

    page.goto("https://the-internet.herokuapp.com/dropdown")

    expect(
        page.get_by_role("heading", name="Dropdown List", exact=True)
    ).to_be_visible()

    dropdown = page.locator("#dropdown")

    dropdown.select_option("2")
    expect(dropdown).to_have_value("2")

    dropdown.select_option("1")
    expect(dropdown).to_have_value("1")

def test_revision_checkbox(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    checkbox = page.locator('input[type="checkbox"]')
    expect(checkbox.nth(0)).not_to_be_checked()
    checkbox.nth(0).check()
    expect(checkbox.nth(0)).to_be_checked()

    expect(checkbox.nth(1)).to_be_checked()
    checkbox.nth(1).uncheck()
    expect(checkbox.nth(1)).not_to_be_checked()



def test_revision_dialog(page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    page.once("dialog",lambda dialog: dialog.accept())
    page.get_by_role("button",name="Click for JS Alert").click()
    expect(page.get_by_text("You successfully clicked an alert")).to_be_visible()

    page.once("dialog",lambda dialog: dialog.dismiss())
    page.get_by_role("button",name="Click for JS Confirm").click()
    expect(page.get_by_text("You clicked: Cancel")).to_be_visible()

    page.once("dialog",lambda dialog: dialog.accept("Playwright Python"))
    page.get_by_role("button",name="Click for JS Prompt").click()
    expect(page.get_by_text("You entered: Playwright Python")).to_be_visible()

def test_revision_new_window(page):
    page.goto("https://the-internet.herokuapp.com/windows")
    expect(page.get_by_role("heading",name="Opening a new window", exact=True)).to_be_visible()
    with page.expect_popup() as new_tab_info:
        page.get_by_role("link",name="Click Here").click()

    new_tab = new_tab_info.value
    expect(new_tab).to_have_url("https://the-internet.herokuapp.com/windows/new")
    expect(new_tab.get_by_role("heading",name="New Window", exact=True)).to_be_visible()
    expect(page.get_by_role("heading",name="Opening a new window", exact=True)).to_be_visible()

def test_revision_frame(page):
    page.goto("https://the-internet.herokuapp.com/iframe")
    expect(page.get_by_role("heading",name="An iFrame containing the TinyMCE WYSIWYG Editor", exact=True)).to_be_visible()

    frame = page.frame_locator("#mce_0_ifr").locator("#tinymce")
    expect(frame).to_be_visible()
    frame.clear()
    frame.fill("Learning Playwright Python")
    expect(frame).to_have_text("Learning Playwright Python")

def test_revision_upload(page):
    page.goto("https://the-internet.herokuapp.com/upload")
    expect(page.get_by_role("heading",name="File Uploader", exact = True)).to_be_visible()
    page.locator("#file-upload").set_input_files("C:/Playwright_Python/auth.json")
    page.locator("#file-submit").click()
    
    expect(page.get_by_role("heading",name="File Uploaded!", exact = True)).to_be_visible()
    expect(page.get_by_text("auth.json")).to_be_visible()

def test_revision_download(page):
    page.goto("https://the-internet.herokuapp.com/download")
    expect(page.get_by_role("heading",name="File Downloader", exact = True)).to_be_visible()

    with page.expect_download() as download_info:
        page.get_by_text("some-file.txt").click()

    download = download_info.value
    download.save_as("C:/Playwright_Python/downloads/some-file.txt")  

def test_revision_keypress(page):
    page.goto("https://the-internet.herokuapp.com/key_presses")
    expect(page.get_by_role("heading",name="Key Presses", exact = True)).to_be_visible()
    page.locator("#target").focus()
    page.locator("#target").press("Enter")
    expect(page.get_by_text("You entered: ENTER")).to_be_visible()
    page.locator("#target").clear()
    page.locator("#target").fill("Playwright")
    expect(page.locator("#target")).to_have_value("Playwright")