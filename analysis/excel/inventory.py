"""
Inventory analysis.
"""

from __future__ import annotations

from openpyxl.worksheet.worksheet import Worksheet


LOW_STOCK_THRESHOLD = 5


class InventoryAnalyzer:

    def summarize(
        self,
        sheet: Worksheet,
        mapping: dict[str, str],
        header_row: int = 1,
    ) -> dict[str, int | float]:

        headers = {
            str(cell.value).strip(): index + 1
            for index, cell in enumerate(sheet[header_row])
            if cell.value
        }

        def column(field: str):

            header = mapping.get(field)

            if header is None:
                return None

            return headers.get(header)

        current_col = column("current_qty")
        sale_col = column("sale_qty")
        balance_col = column("balance")
        cost_col = column("cost_price")
        retail_col = column("retail_price")

        rows = 0
        total_current = 0
        total_sale = 0
        total_balance = 0

        inventory_cost = 0.0
        inventory_retail = 0.0

        low_stock_items = 0
        out_of_stock_items = 0

        first_data_row = header_row + 1

        for row in range(first_data_row, sheet.max_row + 1):

            rows += 1

            current = (
                sheet.cell(row, current_col).value or 0
                if current_col else 0
            )

            sale = (
                sheet.cell(row, sale_col).value or 0
                if sale_col else 0
            )

            balance = (
                sheet.cell(row, balance_col).value or 0
                if balance_col else 0
            )

            cost = (
                sheet.cell(row, cost_col).value or 0
                if cost_col else 0
            )

            retail = (
                sheet.cell(row, retail_col).value or 0
                if retail_col else 0
            )

            total_current += current
            total_sale += sale
            total_balance += balance

            inventory_cost += current * cost
            inventory_retail += current * retail

            if current <= 0:
                out_of_stock_items += 1
            elif current <= LOW_STOCK_THRESHOLD:
                low_stock_items += 1

        return {
            "rows": rows,
            "current_qty": total_current,
            "sale_qty": total_sale,
            "balance_qty": total_balance,
            "inventory_cost": inventory_cost,
            "inventory_retail": inventory_retail,
            "low_stock_items": low_stock_items,
            "out_of_stock_items": out_of_stock_items,
        }
