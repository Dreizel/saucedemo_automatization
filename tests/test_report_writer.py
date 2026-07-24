import openpyxl

from models.order import Order
from models.product import Product
from reports.report_writer import save_order_report


def test_save_order_report_contains_products_and_order_info(tmp_path):
    products = [
        Product("Sauce Labs Backpack", "carry.all.the.things", 29.99),
        Product("Sauce Labs Bike Light", "A red light isn't the desired", 9.99),
    ]

    order = Order(
        payment="SauceCard #31337 (approved)",
        shipping="Free Pony Express Delivery!",
        tax="$3.20",
        total="$42.99",
    )

    path = tmp_path / "report.xlsx"
    save_order_report(products, order, str(path))

    assert path.exists()

    workbook = openpyxl.load_workbook(path)
    sheet = workbook.active

    values = [
        cell.value
        for row in sheet.iter_rows()
        for cell in row
        if cell.value is not None
    ]

    assert "Sauce Labs Backpack" in values
    assert "Sauce Labs Bike Light" in values
    assert order.payment in values
    assert order.shipping in values
    assert order.tax in values
    assert order.total in values
