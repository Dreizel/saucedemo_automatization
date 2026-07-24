from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def get_text(self, locator):
        return self.find(locator).text

    def find_all(self, locator):
        return self.wait.until(
            lambda driver: driver.find_elements(*locator)
        )

    def type(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
