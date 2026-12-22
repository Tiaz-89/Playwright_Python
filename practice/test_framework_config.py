# def test_retrieve_url(app_url):
#     print("Selected URL is : ",app_url)

# def test_credentials(credentials):
#     username, password = credentials

#     if username is not None and password is not None:
#         print("Both values are available")

# from playwright.sync_api import expect
# # from pages.dashboard_page import DashboardPage

# def test_login(logged_in_page, test_logger):
#     test_logger.info("Login test started")
#     try:
#         expect(logged_in_page.locator("#flash")).to_contain_text("logged into")

#     except AssertionError:
#         test_logger.error("Login assertion failed")
#         raise

#     finally:    
#         test_logger.info("Login test execution finished")

# def test_logout(logged_in_page):
#     log_out = DashboardPage(logged_in_page)
#     log_out.logout()
#     expect(logged_in_page.locator("#flash")).to_contain_text("logged out")

# def test_logging_example(test_logger):
#     test_logger.info("Framework execution started")
#     test_logger.info("Login page opened")
#     test_logger.warning("This is a warning message")
#     test_logger.error("This is an error message")

from playwright.sync_api import expect
from pages.dashboard_page import DashboardPage
import pytest

@pytest.mark.smoke
def test_framework_login(logged_in_page, test_logger, screenshot_on_failure):
    test_logger.info ("Login test started")

    try:
        expect(logged_in_page.locator("#flash")).to_contain_text("logged into")

    except AssertionError:
        test_logger.error("Login test assertion failed")
        raise
    
    finally:
        test_logger.info("Login test execution is finished")

@pytest.mark.regression
def test_framework_logout(logged_in_page, test_logger, screenshot_on_failure):
    log_out = DashboardPage(logged_in_page)
    test_logger.info ("Logout test started")

    log_out.logout()

    try:
        expect(logged_in_page.locator("#flash")).to_contain_text("logged out")

    except AssertionError:
        test_logger.error ("Logout test assertion failed")
        raise

    finally:
        test_logger.info ("Logout test execution finished")


