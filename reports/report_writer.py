import os
import openpyxl

from openpyxl.styles import Font


def save_order_report(products, order, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Order"

    sheet["A1"] = "Товары в заказе"
    sheet["A1"].font = Font(bold=True, size=13)

    sheet.append(["Наименование", "Описание", "Цена"])
    for cell in sheet[2]:
        cell.font = Font(bold=True)
    for product in products:
        sheet.append([product.name, product.description, product.price])

    for row_cells in sheet.iter_rows(min_row=3, max_row=2 + len(products), min_col=3, max_col=3):
        for cell in row_cells:
            cell.number_format = '"$"#,##0.00'

    sheet.append([])

    header_row = sheet.max_row + 1
    sheet.cell(row=header_row, column=1, value="Информация о заказе").font = Font(bold=True, size=13)

    sheet.append(["Payment Information", order.payment])
    sheet.append(["Shipping Information", order.shipping])
    sheet.append(["Tax", order.tax])
    sheet.append(["Total", order.total])

    for column_cells in sheet.columns:
        lengths = [
            len(str(cell.value))
            for cell in column_cells
            if cell.value is not None
        ]
        width = max(lengths) + 4 if lengths else 10
        sheet.column_dimensions[column_cells[0].column_letter].width = width

    workbook.save(path)
