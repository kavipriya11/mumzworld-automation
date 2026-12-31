from selenium.webdriver.common.by import By
from web.pages.base_page import BasePage


class ProductAndCartPage(BasePage):
    ADD_TO_CART_BUTTON = (
        By.XPATH,
        "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add to cart') or contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'add to bag')]",
    )
    CART_LINK = (By.CSS_SELECTOR, "a[href*='/cart'], [data-testid*='cart']")
    CART_ITEM_TITLE = (
        By.CSS_SELECTOR,
        "[data-testid*='cart'] a[href*='/p'], main a[href*='/p'], [class*='cart'] a",
    )
    CART_QTY_INPUT = (By.CSS_SELECTOR, "input[type='number'], [data-testid*='qty'], input[aria-label*='quantity' i]")
    CART_BADGE = (By.CSS_SELECTOR, "[data-testid*='cart-count'], a[href*='/cart'] span")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON, name="Add to Cart button")

    def open_cart(self):
        self.click(self.CART_LINK, name="Cart link")

    def read_cart_snapshot(self):
        title = self.find_visible(self.CART_ITEM_TITLE, name="cart item title").text.strip()
        qty_el = self.find_visible(self.CART_QTY_INPUT, name="cart quantity input")
        qty_raw = qty_el.get_attribute("value") or qty_el.text or "1"
        qty = int("".join(ch for ch in qty_raw if ch.isdigit()) or "1")

        try:
            badge_raw = self.driver.find_element(*self.CART_BADGE).text
            badge = int("".join(ch for ch in badge_raw if ch.isdigit()) or str(qty))
        except Exception:
            badge = qty
        return title, qty, badge
