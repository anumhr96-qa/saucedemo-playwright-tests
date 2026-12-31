import os

import pytest

from pages.login_page import LoginPage


@pytest.fixture(scope="session", autouse=True)
def use_data_test_ids(playwright):
    # The site marks elements with data-test, not data-testid.
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def password():
    value = os.getenv("SAUCE_PASSWORD")
    if not value:
        pytest.fail("Set SAUCE_PASSWORD. The demo password is shown on the saucedemo.com login page.")
    return value


@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open()
    return login


@pytest.fixture
def logged_in(page, login_page, password):
    login_page.login("standard_user", password)
    return page
