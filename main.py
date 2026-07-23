from config.settings import (
    BASE_URL,
    USERNAME,
    PASSWORD,
    SELECTED_PRODUCTS
)

from pages.cart_page import CartPage
from pages.login_page import LoginPage
from core.driver_manager import DriverManager
from pages.inventory_page import InventoryPage


def main():
    driver = DriverManager.create_driver()

    login_page = LoginPage(driver)

    login_page.open(BASE_URL)

    login_page.login(
        USERNAME,
        PASSWORD
    )

    if login_page.is_login_in():
        print("Authorization successful")
    else:
        print("Authorization error")

    print(driver.current_url)

    inventory_page = InventoryPage(driver)
    inventory_page.add_products_to_cart(
        SELECTED_PRODUCTS
    )

    selected_products = (
        inventory_page.get_selected_products(
            SELECTED_PRODUCTS
        )
    )

    removed_product = selected_products.pop(1)

    print(
        f"Removed from memory: {removed_product.name}"
    )

    cart_page = CartPage(driver)
    cart_page.open_cart()

    print(driver.current_url)

    cart_page.sync_with_products(selected_products)

    print(cart_page.get_product_names())

    input("Нажмите Enter для закрытия браузера...")


if __name__ == "__main__":
    main()
