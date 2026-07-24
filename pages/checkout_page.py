from models.order import Order
from pages.base_page import BasePage

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage(BasePage):
    CHECKOUT_BUTTON = (
        By.ID,
        "checkout"
    )

    FIRST_NAME = (
        By.ID,
        "first-name"
    )

    LAST_NAME = (
        By.ID,
        "last-name"
    )

    POSTAL_CODE = (
        By.ID,
        "postal-code"
    )

    CONTINUE_BUTTON = (
        By.ID,
        "continue"
    )

    PAYMENT_INFO = (
        By.CSS_SELECTOR,
        "div[data-test='payment-info-value']"
    )

    SHIPPING_INFO = (
        By.CSS_SELECTOR,
        "div[data-test='shipping-info-value']"
    )

    TAX = (
        By.CLASS_NAME,
        "summary_tax_label"
    )

    TOTAL = (
        By.CLASS_NAME,
        "summary_total_label"
    )

    FINISH_BUTTON = (
        By.ID,
        "finish"
    )

    GENERATE_PDF_BUTTON = (
        By.ID,
        "generate-pdf-order"
    )

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        self.wait.until(EC.url_contains("checkout-step-one"))

    def fill_information(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)
        self.wait.until(EC.url_contains("checkout-step-two"))

    def get_order_info(self):
        return Order(
            payment=self.get_text(self.PAYMENT_INFO),
            shipping=self.get_text(self.SHIPPING_INFO),
            tax=self.get_text(self.TAX),
            total=self.get_text(self.TOTAL),
        )

    def download_pdf(self):
        self.click(self.GENERATE_PDF_BUTTON)

    def finish(self):
        self.click(self.FINISH_BUTTON)
