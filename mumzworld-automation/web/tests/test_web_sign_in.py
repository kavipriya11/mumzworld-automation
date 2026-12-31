import pytest
from config import Config
from web.pages.home_page import HomePage
from web.pages.login_page import LoginPage


@pytest.mark.skipif(not Config.has_credentials(), reason="Set MUMZWORLD_EMAIL and MUMZWORLD_PASSWORD env vars")
def test_a1_web_sign_in(driver):
    home = HomePage(driver, timeout=Config.DEFAULT_TIMEOUT)
    login = LoginPage(driver, timeout=Config.DEFAULT_TIMEOUT)

    home.open_home(Config.BASE_URL)
    home.open_account_area()
    login.choose_sign_in()
    login.login(Config.EMAIL, Config.PASSWORD)

    account_text = login.get_account_info_text()
    assert account_text, f"Expected visible account info after sign in for {Config.EMAIL}, got empty text."
