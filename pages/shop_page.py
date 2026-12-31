class ShopPage:
    def __init__(self, page):
        self.page = page
        self.title = page.get_by_test_id("title")
        self.names = page.get_by_test_id("inventory-item-name")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.sort_box = page.get_by_test_id("product-sort-container")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")

    def add(self, product):
        self.page.get_by_test_id(f"add-to-cart-{product}").click()

    def remove(self, product):
        self.page.get_by_test_id(f"remove-{product}").click()

    def sort(self, value):
        self.sort_box.select_option(value)

    def price_values(self):
        return [float(text.replace("$", "")) for text in self.prices.all_inner_texts()]

    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.page.get_by_role("button", name="Open Menu").click()
        self.page.get_by_test_id("logout-sidebar-link").click()
