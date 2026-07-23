from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config.settings import (
    BASE_URL,
    USERNAME,
    PASSWORD,
    SELECTED_PRODUCTS
)

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def main():
    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )

    driver.maximize_window()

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

    for product in selected_products:
        print(product)

    input("Нажмите Enter для закрытия браузера...")


if __name__ == "__main__":
    main()
