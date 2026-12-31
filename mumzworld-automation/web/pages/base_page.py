from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        self.driver.get(url)

    def find_visible(self, locator, name="element"):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException as exc:
            raise AssertionError(
                f"Expected visible {name} using {locator} on {self.driver.current_url}, "
                f"but timed out after {self.wait._timeout}s."
            ) from exc

    def click(self, locator, name="element"):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException as exc:
            raise AssertionError(
                f"Expected clickable {name} using {locator} on {self.driver.current_url}, "
                f"but timed out after {self.wait._timeout}s."
            ) from exc

    def type_text(self, locator, text, name="input"):
        element = self.find_visible(locator, name=name)
        element.clear()
        element.send_keys(text)
