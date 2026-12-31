import re

import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage
from pages.shop_page import ShopPage


def known_bug(reason):
    # strict=True: if the bug gets fixed, the test fails so the marker is removed.
    return pytest.mark.xfail(reason=reason, raises=AssertionError, strict=True)


@pytest.fixture
def checkout(logged_in):
    shop = ShopPage(logged_in)
    shop.add("sauce-labs-backpack")
    shop.add("sauce-labs-bike-light")
    shop.open_cart()
    page = CheckoutPage(logged_in)
    page.start()
    return page


def money(locator):
    return float(locator.inner_text().split("$")[1])


def test_tc11_complete_an_order(checkout):
    checkout.fill_details("Asha", "Demo", "143001")
    checkout.finish()
    expect(checkout.confirmation).to_have_text("Thank you for your order!")


def test_tc12_missing_first_name(checkout):
    checkout.fill_details("", "Demo", "143001")
    expect(checkout.error).to_contain_text("First Name is required")


def test_tc13_missing_postal_code(checkout):
    checkout.fill_details("Asha", "Demo", "")
    expect(checkout.error).to_contain_text("Postal Code is required")


def test_tc14_total_is_correct(checkout):
    checkout.fill_details("Asha", "Demo", "143001")
    prices = ShopPage(checkout.page).price_values()
    assert money(checkout.subtotal) == pytest.approx(sum(prices))
    assert money(checkout.total) == pytest.approx(sum(prices) + money(checkout.tax))


@known_bug("BUG01: checkout can be started with an empty cart")
def test_tc15_empty_cart_is_blocked(logged_in):
    ShopPage(logged_in).open_cart()
    CheckoutPage(logged_in).start()
    expect(logged_in).not_to_have_url(re.compile("checkout-step-one"), timeout=2000)


@known_bug("BUG02: fields containing only spaces are accepted")
def test_tc17_only_spaces_are_rejected(checkout):
    checkout.fill_details("   ", "   ", "   ")
    expect(checkout.error).to_be_visible(timeout=2000)


@known_bug("BUG03: an invalid postal code is accepted")
def test_tc18_invalid_postal_code_is_rejected(checkout):
    checkout.fill_details("Asha", "Demo", "abc!@#")
    expect(checkout.error).to_be_visible(timeout=2000)


@known_bug("BUG04: numbers and symbols are accepted as a name")
def test_tc19_invalid_name_is_rejected(checkout):
    checkout.fill_details("123", "@#$", "12345")
    expect(checkout.error).to_be_visible(timeout=2000)
