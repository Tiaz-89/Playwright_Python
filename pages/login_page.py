# class LoginPage:
#     def __init__(self,page):
#         self.page=page

#         self.username=page.locator("#username")
#         self.password=page.locator("#password")
#         self.login_button=page.get_by_role("button",name="Login")

#     def login(self,username,password):
#         self.username.fill(username)
#         self.password.fill(password)
#         self.login_button.click()


# class DashboardPage:
#     def __init__(self,page):
#         self.page=page

#         self.logout_button=page.get_by_role("link",name="Logout")

#     def logout(self):
#         self.logout_button.click()


class LoginPage:
    def __init__(self,page):
        self.page = page

        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.get_by_role("button",name="Login")
        self.error_msg = page.locator(".error-message-container.error")
        
    def login(self,username,password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def error_message_locator(self):
        return self.error_msg

    
