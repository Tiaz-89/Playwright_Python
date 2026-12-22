from playwright.sync_api import expect
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

def test_verify_header(page):
    page.goto("https://www.saucedemo.com/")
    valid_login = LoginPage(page)
    valid_login.login("standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    inventory = InventoryPage(page)
    expect(inventory.inventory_items).to_have_count(6)
    assert inventory.get_product_count() == 6

def test_product_count(page):
    page.goto("https://www.saucedemo.com/")
    valid_login = LoginPage(page)
    valid_login.login("standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    inventory = InventoryPage(page)
    expect(inventory.inventory_items).to_have_count(6)
    assert inventory.get_product_count() == 6

def test_add_to_cart(page):
    page.goto("https://www.saucedemo.com/")
    valid_login = LoginPage(page)
    valid_login.login("standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    inventory = InventoryPage(page)
    inventory.add_product_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge()).to_have_text("1")

def test_sort(page):
    page.goto("https://www.saucedemo.com/")
    valid_login = LoginPage(page)
    valid_login.login("standard_user","secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    inventory = InventoryPage(page)
    inventory.sort_products("lohi")
    price = inventory.get_product_prices()
    assert price == sorted(price)
    


