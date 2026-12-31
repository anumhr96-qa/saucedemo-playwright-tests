# Demo Project: Sauce Demo UI Tests with Playwright

UI tests in Python (Playwright and pytest, Page Object Model) for [Sauce Demo](https://www.saucedemo.com), a public practice shop.

The 20 tests follow the test cases in [saucedemo-manual-testing](https://github.com/anumhr96-qa/saucedemo-manual-testing).

## What is covered

Login and logout, product sorting and details, cart, checkout and order total.

The four bugs found in manual testing (BUG01 to BUG04) are marked as expected failures. If one gets fixed, its test fails so the marker can be removed.

## How to run

```
pip install -r requirements.txt
playwright install chromium
```

Set `SAUCE_PASSWORD` to the demo password shown on the Sauce Demo login page, then run `pytest`. In Windows PowerShell: `$env:SAUCE_PASSWORD = "<demo password>"`.

In GitHub Actions, add `SAUCE_PASSWORD` as a repository secret, then run the "UI tests" workflow from the Actions tab.
