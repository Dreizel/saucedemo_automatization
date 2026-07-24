import os

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

from config.settings import DOWNLOAD_DIR


class DriverManager:
    @staticmethod
    def create_driver():
        os.makedirs(DOWNLOAD_DIR, exist_ok=True)

        options = Options()
        options.add_experimental_option(
            "prefs",
            {
                "download.default_directory": DOWNLOAD_DIR,
                "download.prompt_for_download": False,
                "plugins.always_open_pdf_externally": True,
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
                "profile.password_manager_leak_detection": False,
            },
        )

        options.add_argument("--disable-notifications")
        options.add_argument("--disable-save-password-bubble")


        options.add_argument("--password-store=basic")

        driver = webdriver.Chrome(
            service=Service(
                ChromeDriverManager().install()
            ),
            options=options,
        )

        driver.maximize_window()

        return driver
