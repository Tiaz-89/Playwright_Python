from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from playwright.sync_api import expect
import os

def test_valid_info(checkout_page):
    expect(checkout_page.page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    checkout_page.enter_details("abu","thahir","123")
    checkout_page.continue_checkout()
    expect(checkout_page.page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    checkout_page.finish_order()
    expect(checkout_page.page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(checkout_page.get_confirmation_message()).to_contain_text("Thank you for your order")

def test_invalid_info(page):
    page.goto("https://www.saucedemo.com/")
    valid_login = LoginPage(page)
    valid_login.login("standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    inventory = InventoryPage(page)
    products=["Sauce Labs Backpack","Sauce Labs Onesie"]
    for product in products:
        inventory.add_product_to_cart(product)

    expect(inventory.cart_badge()).to_have_text("2")
    inventory.open_cart()
    cart = CartPage(page)
    cart.proceed_to_checkout()
    checkout = CheckoutPage(page)
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")   

    checkout.enter_details("abu","thahir","")
    checkout.continue_checkout()
    expect(page.locator("[data-test='error']")).to_contain_text("Postal Code is required")

    checkout.enter_details("","thahir","123")
    checkout.continue_checkout()
    expect(page.locator("[data-test='error']")).to_contain_text("First Name is required")

    checkout.enter_details("abu","","123")
    checkout.continue_checkout()
    expect(page.locator("[data-test='error']")).to_contain_text("Last Name is required")


def test_end_to_end(inventory_page):
    expect(inventory_page.page).to_have_url("https://www.saucedemo.com/cart.html")
    cart = CartPage(inventory_page.page)

    expect(cart.cart_item).to_have_count(2)
    assert cart.get_cart_product_count() == 2

    cart.remove_product_from_cart("Sauce Labs Onesie")

    expect(cart.cart_item).to_have_count(1)
    assert cart.get_cart_product_count() == 1

    cart.proceed_to_checkout()

    checkout = CheckoutPage(inventory_page.page)
    expect(checkout.checkout_title()).to_contain_text("Checkout: Your Information")
    expect(checkout.page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")

    checkout.enter_details("abc","iop","123")
    checkout.continue_checkout()
    expect(checkout.checkout_title()).to_contain_text("Checkout: Overview")
    expect(checkout.page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")

    checkout.finish_order()
    expect(checkout.page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(checkout.get_confirmation_message()).to_contain_text("Thank you for your order")

def test_unique_user(test_user):
    data = test_user
    assert data["username"].startswith("test_user_")
    assert data["email"].endswith("@example.com")
    assert data["username"] != data["email"]


def test_temp(temporary_test_data):
    assert os.path.exists(temporary_test_data)
    with open(temporary_test_data,"r")as file:
        data = file.read()

    assert "Username: test_user" in data
    assert "Email: test@example.com" in data
