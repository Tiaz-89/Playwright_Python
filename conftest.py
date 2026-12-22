import pytest, os, json, logging, uuid
from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pathlib import Path


# from dotenv import load_dotenv
# from playwright.sync_api import sync_playwright
# load_dotenv()

# @pytest.fixture
# def open_example(page):
#     page.goto("https://example.com")
#     return page

# # @pytest.fixture
# # def login_page(page):
# #     page.goto("https://the-internet.herokuapp.com/login")
# #     login_pg = LoginPage(page)
# #     login_pg.login("tomsmith","SuperSecretPassword!")
# #     return page

def pytest_addoption(parser):
    parser.addoption("--env",action ="store", default="qa")

config_path = Path(__file__).resolve().parent / "config" / "config.json"

with open(config_path,"r") as f:
    data = json.load(f)

@pytest.fixture
def app_url(request):
    env = request.config.getoption("--env")
    env_url = data[env]["base_url"]
    return env_url

# @pytest.fixture
# def credentials():
#     uname = os.environ.get("APP_USERNAME")
#     pwd = os.environ.get("APP_PASSWORD")

#     if not uname or not pwd:
#         pytest.fail("Username or password environment variable is missing")

#     return uname,pwd

# @pytest.fixture
# def logged_in_page(page, app_url, credentials):
#     page.goto (app_url + "/login")
#     username, password = credentials
#     logged_in = LoginPage(page)
#     logged_in.login(username,password) 
#     return page

# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     report = outcome.get_result()

#     setattr(item, "rep_" + report.when, report)


# @pytest.fixture
# def screenshot_on_failure(request, page):
#     yield page

#     if hasattr(request.node, "rep_call"):
#         if request.node.rep_call.failed:
#             screenshot_dir = (
#                 Path(__file__).resolve().parent
#                 / "reports"
#                 / "screenshots"
#             )

#             screenshot_dir.mkdir(parents=True, exist_ok=True)

#             screenshot_path = screenshot_dir / f"{request.node.name}.png"

#             page.screenshot(path=str(screenshot_path))

#             print(f"Screenshot saved: {screenshot_path}")


# @pytest.fixture
# def test_logger():
#     logger = logging.getLogger("automation")
#     logger.setLevel(logging.INFO)
#     file_handler = logging.FileHandler("reports/automation.log",mode="a", encoding="utf-8")
#     logger.addHandler(file_handler)
#     formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
#     file_handler.setFormatter(formatter)

#     yield logger

#     logger.removeHandler(file_handler)
#     file_handler.close()

# # @pytest.fixture
# # def api_request():
# #     with sync_playwright() as p:
# #         request = p.request.new_context()
# #         yield request
# #         request.dispose()

@pytest.fixture
def api_request(playwright):
    
    request = playwright.request.new_context()
    yield request
    request.dispose()

# @pytest.fixture
# def create_post(api_request)    :
#     response = api_request.post("https://jsonplaceholder.typicode.com/posts", data = {
#         "title": "Framework Practice",
#         "body": "Learning API setup and teardown",
#         "userId": 1
#     })

#     data = response.json()
#     postid = data["id"]

#     yield postid

#     delete_response = api_request.delete(f"https://jsonplaceholder.typicode.com/posts/{postid}")

#     assert delete_response.status == 200

    
# @pytest.fixture
# def api_test_data():
#     data_path = Path(__file__).resolve().parent / "test_data" / "api_test_data.json"

#     with open (data_path,"r") as file:
#         data = json.load(file)
#         return data["post"]


#####################################################################################

# from pages.login_page import LoginPage
# import pytest, logging

logger = logging.getLogger()

@pytest.fixture
def login_page(app_url,page):
    page.goto(app_url+"/login")

    logger.info("Test execution started")
    yield page
    logger.info("Test execution completed")

@pytest.fixture    
def auth_save(page):

    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").fill("tomsmith")
    page.locator("#password").fill("SuperSecretPassword!")
    page.get_by_role("button",name="Login").click()

    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

    page.context.storage_state(path="auth.json")

@pytest.fixture(scope="module")
def browser_setup():
    print("Browser setup started")
    return "Playwright Browser Ready"

@pytest.fixture
def test_user():

    unique_id = uuid.uuid4().hex[:8]

    username = f"test_user_{unique_id}"
    email = f"{unique_id}@example.com"

    print(username)
    print(email)

    data = {"username":username,"email":email,"status":"active"}
    yield data
    print("Test user cleanup completed")




@pytest.fixture
def logged_in_page(page):
    test_data_path = Path(__file__).resolve().parent /"test_data" /"login_data.json"

    with open (test_data_path,"r") as file:
        data = json.load(file)
        username = data["valid_user"]["username"]
        password = data["valid_user"]["password"]

    page.goto("https://www.saucedemo.com/")

    login = LoginPage(page)
    login.login(username, password)

    return page


@pytest.fixture
def inventory_page(logged_in_page):

    product_data_path = Path(__file__).resolve().parent /"test_data" /"product_data.json"
    
    with open (product_data_path,"r") as file:
        data = json.load(file)
        product_1 = data["products"]["product_1"]
        product_2 = data["products"]["product_2"]

    inventory = InventoryPage(logged_in_page)
    products=[product_1,product_2]
    for product in products:
        inventory.add_product_to_cart(product)

    inventory.open_cart()

    return inventory

@pytest.fixture
def cart_page(inventory_page):
    cart = CartPage(inventory_page.page)
    
    return cart

@pytest.fixture
def checkout_page(cart_page):

    cart_page.proceed_to_checkout()
    checkout = CheckoutPage(cart_page.page)

    return checkout


# Task: Create and clean up a temporary test file
# Create a pytest fixture named temporary_test_data that:
# 1. Creates a temporary text file before the test.
# 2. Writes some test data into the file.
# 3. Returns the file path to the test.
# 4. After the test finishes, deletes the temporary file.
# Write a test named test_temporary_data that:
# - Receives the fixture.
# - Verifies that the file exists.
# - Reads the file and verifies its contents.
# One additional requirement: Make sure the file is deleted even if an assertion fails.

# Try implementing it yourself. I'll review your code when you share it.

@pytest.fixture
def temporary_test_data():
    fname = "test_data.txt"
    with open(fname, "w") as file:
        file.write("Username: test_user")
        file.write("\nEmail: test@example.com")

    yield os.getcwd()+"\\"+fname

    os.remove(fname)
    if not os.path.exists(fname):
        print("File deleted successfully")