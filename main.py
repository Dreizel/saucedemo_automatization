from config.settings import (
    BASE_URL,
    USERNAME,
    PASSWORD,
    SELECTED_PRODUCTS,
    FIRST_NAME,
    LAST_NAME,
    POSTAL_CODE,
    DOWNLOAD_DIR,
    REPORT_PATH,
)

from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from core.driver_manager import DriverManager
from pages.inventory_page import InventoryPage
from reports.report_writer import save_order_report
from core.download_utils import wait_for_download, snapshot_dir


def main():
    driver = DriverManager.create_driver()

    try:
        login_page = LoginPage(driver)
        login_page.open(BASE_URL)
        login_page.login(USERNAME, PASSWORD)

        if not login_page.is_login_in():
            raise Exception("Login failed")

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
        cart_page.sync_with_products(selected_products)

        checkout_page = CheckoutPage(driver)
        checkout_page.checkout()
        checkout_page.fill_information(
            FIRST_NAME,
            LAST_NAME,
            POSTAL_CODE,
        )

        order = checkout_page.get_order_info()

        checkout_page.finish()

        files_before = snapshot_dir(DOWNLOAD_DIR)
        checkout_page.download_pdf()
        pdf_path = wait_for_download(DOWNLOAD_DIR, files_before)
        print(f"PDF сохранен: {pdf_path}")

        save_order_report(
            selected_products,
            order,
            REPORT_PATH,
        )
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
