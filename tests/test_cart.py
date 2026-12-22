from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.cart_page import CartPage

def test_verify_cart_heading(page):
    page.goto("https://www.saucedemo.com/")
    valid_login = LoginPage(page)
    valid_login.login("standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    inventory = InventoryPage(page)
    inventory.open_cart()
    cart = CartPage(page)
    expect(cart.get_cart_heading()).to_have_text("Your Cart")

def test_add_products_to_cart(logged_in_page):
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/inventory.html")
    inventory = InventoryPage(logged_in_page)
    products=["Sauce Labs Backpack","Sauce Labs Onesie"]
    for product in products:
        inventory.add_product_to_cart(product)

    expect(inventory.cart_badge()).to_have_text("2")
    inventory.open_cart()
    cart = CartPage(logged_in_page)
    expect(cart.get_cart_heading()).to_have_text("Your Cart")
    assert cart.get_cart_product_count() == len(products)

# def test_remove_product_from_cart(cart_page):
#     cart = CartPage(cart_page)
#     expect(cart.get_cart_heading()).to_have_text("Your Cart")
#     assert cart.get_cart_product_count() == 2

#     cart.remove_product_from_cart("Sauce Labs Backpack")
#     assert cart.get_cart_product_count() == 1
#     expect(cart.product()).to_have_text("Sauce Labs Onesie")

def test_remove_product_from_cart(cart_page):
    cart = cart_page
    
    expect(cart.get_cart_heading()).to_have_text("Your Cart")
    assert cart.get_cart_product_count() == 2

    cart.remove_product_from_cart("Sauce Labs Backpack")
    assert cart.get_cart_product_count() == 1
    expect(cart.product()).to_have_text("Sauce Labs Onesie")

def test_checkout(inventory_page):
    inventory = inventory_page
    expect(inventory.cart_badge()).to_have_text("2")
    cart = CartPage(inventory.page)
    expect(cart.get_cart_heading()).to_have_text("Your Cart")
    assert cart.get_cart_product_count() == 2
    cart.proceed_to_checkout()
    expect(inventory.page.locator(".title")).to_have_text("Checkout: Your Information")