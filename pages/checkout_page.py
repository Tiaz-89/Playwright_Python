class CheckoutPage:
    def __init__(self,page):
        self.page = page

        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.cancel = page.locator("#cancel")
        self.continue_button = page.locator("#continue")
        self.finish = page.locator("#finish")
        self.back_home = page.locator("#back-to-products")
        self.confirmation_message = page.locator(".complete-header")
        self.title = page.locator(".title")

    def enter_details(self,fname,lname,zip):
        self.first_name.fill(fname)
        self.last_name.fill(lname)
        self.postal_code.fill(zip)

    def continue_checkout(self):
        self.continue_button.click()

    def finish_order(self):
        self.finish.click()

    def back_to_products(self):
        self.back_home.click()

    def get_confirmation_message(self):
        return self.confirmation_message 

    def checkout_title(self):
        return self.title
