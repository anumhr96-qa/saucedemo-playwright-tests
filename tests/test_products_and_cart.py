import pytest
from playwright.sync_api import expect

from pages.shop_page import ShopPage

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


@pytest.fixture
def shop(logged_in):
    return ShopPage(logged_in)


def test_tc05_sort_price_low_to_high(shop):
    shop.sort("lohi")
    prices = shop.price_values()
    assert prices == sorted(prices)


def test_tc06_sort_name_z_to_a(shop):
    shop.sort("za")
    names = shop.names.all_inner_texts()
    assert names == sorted(names, reverse=True)


def test_tc07_details_match_the_list(shop):
    name = shop.names.first.inner_text()
    price = shop.prices.first.inner_text()
    image = shop.page.locator(".inventory_item img").first.get_attribute("src")
    shop.names.first.click()
    expect(shop.names).to_have_text([name])
    expect(shop.prices).to_have_text([price])
    expect(shop.page.locator(".inventory_details_img")).to_have_attribute("src", image)


def test_tc08_add_two_products(shop):
    shop.add(BACKPACK)
    shop.add(BIKE_LIGHT)
    expect(shop.cart_badge).to_have_text("2")


def test_tc09_remove_a_product(shop):
    shop.add(BACKPACK)
    shop.remove(BACKPACK)
    expect(shop.cart_badge).to_have_count(0)


def test_tc10_cart_kept_after_browsing(shop):
    shop.add(BACKPACK)
    shop.names.nth(1).click()
    shop.page.get_by_test_id("back-to-products").click()
    shop.open_cart()
    expect(shop.names).to_have_text(["Sauce Labs Backpack"])
