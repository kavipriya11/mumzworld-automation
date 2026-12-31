from selenium.webdriver.common.by import By
from web.pages.base_page import BasePage


class LoginPage(BasePage):
    SIGN_IN_LINK = (By.XPATH, "//a[contains(., 'Sign In') or contains(., 'Login')] | //button[contains(., 'Sign In')]")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password'], input[name='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ACCOUNT_INFO = (By.CSS_SELECTOR, "[data-testid='account-name'], [class*='account'] [class*='name']")

    def choose_sign_in(self):
        self.click(self.SIGN_IN_LINK)

    def login(self, email, password):
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def get_account_info_text(self):
        return self.find_visible(self.ACCOUNT_INFO).text.strip()
