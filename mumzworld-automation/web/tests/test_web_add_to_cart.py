from config import Config
from core.cart_verifier import verify_cart_item
from web.pages.home_page import HomePage
from web.pages.product_and_cart_page import ProductAndCartPage


def test_a2_web_add_to_cart(driver):
    home = HomePage(driver, timeout=Config.DEFAULT_TIMEOUT)
    shop = ProductAndCartPage(driver, timeout=Config.DEFAULT_TIMEOUT)

    home.open_home(Config.BASE_URL)
    home.search_item(Config.SEARCH_TERM)
    home.open_first_result()

    shop.add_to_cart()
    shop.open_cart()
    actual_title, actual_qty, badge_count = shop.read_cart_snapshot()

    verify_cart_item(
        actual_title=actual_title,
        actual_qty=actual_qty,
        badge_count=badge_count,
        expected_query=Config.SEARCH_TERM,
        expected_qty=1,
    )
