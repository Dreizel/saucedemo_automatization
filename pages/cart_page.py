from pages.base_page import BasePage

from selenium.webdriver.common.by import By


class CartPage(BasePage):
    CART_BUTTON = (
        By.CLASS_NAME,
        'shopping_cart_link'
    )

    CART_ITEMS = (
        By.CLASS_NAME,
        'cart_item'
    )

    PRODUCT_NAME = (
        By.CLASS_NAME,
        'inventory_item_name'
    )

    REMOVE_BUTTON = (
        By.CSS_SELECTOR,
        'button[id^="remove"]'
    )

    CART_TITLE = (
        By.CLASS_NAME,
        "title"
    )

    def open_cart(self):
        self.click(self.CART_BUTTON)
        self.find(self.CART_TITLE)

    def get_product_names(self):
        names = []
        items = self.driver.find_elements(
            *self.CART_ITEMS
        )
        for item in items:
            names.append(
                item.find_element(
                    *self.PRODUCT_NAME
                ).text
            )
        return names

    def remove_product(self, product_name):
        items = self.driver.find_elements(
            *self.CART_ITEMS
        )
        for item in items:
            current_name = item.find_element(
                *self.PRODUCT_NAME
            ).text

            if current_name == product_name:
                item.find_element(
                    *self.REMOVE_BUTTON
                ).click()

                break

    def sync_with_products(self, products):

        saved_product_names = {
            product.name
            for product in products
        }

        cart_items = self.find_all(
            self.CART_ITEMS
        )

        for item in cart_items:
            product_name = item.find_element(
                *self.PRODUCT_NAME
            ).text

            if product_name not in saved_product_names:
                item.find_element(
                    *self.REMOVE_BUTTON
                ).click()

                break
