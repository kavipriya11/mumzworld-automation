from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from web.pages.base_page import BasePage


class HomePage(BasePage):
    # Replace these with real locators inspected on https://www.mumzworld.com/en
    ACCOUNT_BUTTON = (By.CSS_SELECTOR, "[data-testid='account-btn'], a[href*='account']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search'], input[name*='search']")
    FIRST_PRODUCT_LINK = (By.CSS_SELECTOR, "a[href*='/p/'], [class*='product'] a")

    def open_home(self, url):
        self.open_url(url)

    def open_account_area(self):
        self.click(self.ACCOUNT_BUTTON)

    def search_item(self, query):
        box = self.find_visible(self.SEARCH_INPUT)
        box.clear()
        box.send_keys(query)
        box.send_keys(Keys.ENTER)

    def open_first_result(self):
        link = self.find_visible(self.FIRST_PRODUCT_LINK)
        title = link.text.strip()
        self.click(self.FIRST_PRODUCT_LINK)
        return title
