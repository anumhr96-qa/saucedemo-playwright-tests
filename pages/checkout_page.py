class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self.error = page.get_by_test_id("error")
        self.subtotal = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.confirmation = page.get_by_test_id("complete-header")

    def start(self):
        self.page.get_by_test_id("checkout").click()

    def fill_details(self, first, last, postal_code):
        self.page.get_by_test_id("firstName").fill(first)
        self.page.get_by_test_id("lastName").fill(last)
        self.page.get_by_test_id("postalCode").fill(postal_code)
        self.page.get_by_test_id("continue").click()

    def finish(self):
        self.page.get_by_test_id("finish").click()
