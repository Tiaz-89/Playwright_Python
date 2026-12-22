class CartPage:
    def __init__(self,page):
        self.page = page

        self.cart_heading = page.locator(".title")
        self.cart_item = page.locator(".cart_item")
        self.product_name = page.locator(".inventory_item_name")
        self.product_price = page.locator(".inventory_item_price")
        self.continue_shopping = page.locator("#continue-shopping")
        self.checkout = page.locator("#checkout")

    def remove_product_from_cart(self,product_name):
        product = self.cart_item.filter(has_text=product_name)
        product.get_by_role("button",name="Remove").click()


    def continue_shopping_action(self):
        self.continue_shopping.click()

    def proceed_to_checkout(self):
        self.checkout.click()

    def get_cart_product_count(self):
        return self.cart_item.count()

    def get_cart_heading(self):
        return self.cart_heading

    def product(self):
        return self.product_name
