from pages.base_page import BasePage

from selenium.webdriver.common.by import By


class LoginPage(BasePage):
    USERNAME_INPUT = (
        By.ID,
        'user-name'
    )

    PASSWORD_INPUT = (
        By.ID,
        'password'
    )

    LOGIN_BUTTON = (
        By.ID,
        'login-button'
    )

    INVENTORY_CONTAINER = (
        By.CLASS_NAME,
        'inventory_list'
    )

    def is_login_in(self):
        return self.find(
            self.INVENTORY_CONTAINER
        ).is_displayed()

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.find(
            self.USERNAME_INPUT
        ).send_keys(username)

        self.find(
            self.PASSWORD_INPUT
        ).send_keys(password)

        self.click(
            self.LOGIN_BUTTON
        )
