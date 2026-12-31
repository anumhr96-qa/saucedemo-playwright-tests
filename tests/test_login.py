import re

from playwright.sync_api import expect


def test_tc01_valid_login(logged_in):
    expect(logged_in).to_have_url(re.compile(r"/inventory\.html$"))


def test_tc02_wrong_password(login_page):
    login_page.login("standard_user", "not-the-password")
    expect(login_page.error).to_contain_text("do not match")


def test_tc03_empty_fields(login_page):
    login_page.button.click()
    expect(login_page.error).to_contain_text("Username is required")


def test_tc04_locked_out_user(login_page, password):
    login_page.login("locked_out_user", password)
    expect(login_page.error).to_contain_text("locked out")


def test_tc16_logout_then_back(logged_in, login_page):
    from pages.shop_page import ShopPage

    ShopPage(logged_in).logout()
    expect(login_page.button).to_be_visible()
    logged_in.go_back()
    expect(login_page.error).to_be_visible()
    expect(login_page.button).to_be_visible()


def test_tc20_products_page_without_login(page, login_page):
    page.goto("/inventory.html")
    expect(login_page.error).to_be_visible()
    expect(login_page.button).to_be_visible()
