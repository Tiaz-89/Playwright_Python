class InventoryPage:
    def __init__(self,page):
        self.page = page

        # self.product_header = page.locator(".title")
        self.product_header = page.get_by_text("Products")
        self.inventory_items = page.locator(".inventory_item") 
        self.shopping_cart_badge = page.locator(".shopping_cart_badge")
        self.shopping_cart_link = page.locator(".shopping_cart_link")
        self.product_sorting_dropdown = page.locator(".product_sort_container")
        self.product_prices = page.locator(".inventory_item_price")

    def product_heading(self):
        return self.product_header        

    def get_product_count(self):
        return self.inventory_items.count()

    def add_product_to_cart(self, product_name):
        product = self.inventory_items.filter(has_text=product_name)
        product.get_by_role("button", name="Add to cart").click()        

    def open_cart(self):
        self.shopping_cart_link.click()

    def cart_badge(self):
        return self.shopping_cart_badge

    def sort_products(self,option):
        self.product_sorting_dropdown.select_option(option)

    def get_product_prices(self):
        prices = self.product_prices.all_inner_texts()
        prices = [float(price.replace("$","")) for price in prices]
        return prices
