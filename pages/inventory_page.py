from models.product import Product
from pages.base_page import BasePage

from selenium.webdriver.common.by import By


class InventoryPage(BasePage):
    PRODUCT_CARD = (
        By.CLASS_NAME,
        'inventory_item'
    )

    PRODUCT_NAME = (
        By.CLASS_NAME,
        'inventory_item_name'
    )

    PRODUCT_DESCRIPTION = (
        By.CLASS_NAME,
        'inventory_item_desc'
    )

    PRODUCT_PRICE = (
        By.CLASS_NAME,
        'inventory_item_price'
    )

    ADD_BUTTON = (
        By.CSS_SELECTOR,
        'button[id^="add-to-cart"]'
    )

    def get_all_products(self):
        products = []

        cards = self.driver.find_elements(
            *self.PRODUCT_CARD
        )

        for card in cards:

            name = card.find_element(
                *self.PRODUCT_NAME
            ).text

            description = card.find_element(
                *self.PRODUCT_DESCRIPTION
            ).text

            price_text = card.find_element(
                *self.PRODUCT_PRICE
            ).text

            price = float(
                price_text.replace("$", "")
            )

            products.append(
                Product(
                    name,
                    description,
                    price
                )
            )

        return products

    def _get_products_cards(self):
        return self.driver.find_elements(
            *self.PRODUCT_CARD
        )

    def add_products_to_cart(self, product_names: list[str]):
        cards = self._get_products_cards()

        for card in cards:
            name = card.find_element(
                *self.PRODUCT_NAME
            ).text

            if name in product_names:
                card.find_element(
                    *self.ADD_BUTTON
                ).click()

    def get_selected_products(self, product_names: list[str]):
        all_products = self.get_all_products()

        return [
            product
            for product in all_products
            if product.name in product_names
        ]
