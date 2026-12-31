class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.get_by_test_id("username")
        self.password = page.get_by_test_id("password")
        self.button = page.get_by_test_id("login-button")
        self.error = page.get_by_test_id("error")

    def open(self):
        self.page.goto("/")

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.button.click()
