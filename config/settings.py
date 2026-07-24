import os

BASE_URL = "https://www.saucedemo.com/"

USERNAME = "standard_user"
PASSWORD = "secret_sauce"

SELECTED_PRODUCTS = [
    'Sauce Labs Backpack',
    'Sauce Labs Bike Light',
    'Sauce Labs Bolt T-Shirt',
]

FIRST_NAME = "Ivan"
LAST_NAME = "Ivanov"
POSTAL_CODE = "12345"

DOWNLOAD_DIR = os.path.join(os.getcwd(), "downloads")
REPORT_PATH = os.path.join(os.getcwd(), "output", "order_report.xlsx")
