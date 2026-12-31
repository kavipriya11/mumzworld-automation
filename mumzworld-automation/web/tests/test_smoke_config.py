from config import Config
from core.cart_verifier import verify_cart_item


def test_config_defaults():
    assert Config.BASE_URL.startswith("https://")
    assert Config.SEARCH_TERM == "diaper"


def test_shared_cart_verifier_passes():
    verify_cart_item(
        actual_title="Baby Diaper Pack",
        actual_qty=1,
        badge_count=1,
        expected_query="diaper",
        expected_qty=1,
    )
