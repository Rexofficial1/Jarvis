"""
Supply Chain Intelligence
"""

from __future__ import annotations

from collections import defaultdict

from openpyxl.worksheet.worksheet import Worksheet


class SupplyChainAnalyzer:

    def analyze(
        self,
        sheet: Worksheet,
        mapping: dict[str, str],
        header_row: int = 1,
    ) -> dict:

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

        category_col = column("category")
        brand_col = column("brand")
        qty_col = column("current_qty")
        sale_col = column("sale_qty")

        category_totals = defaultdict(float)
        brand_totals = defaultdict(float)

        dead_stock = 0
        fast_moving = 0
        slow_moving = 0

        first_data_row = header_row + 1

        for row in range(first_data_row, sheet.max_row + 1):

            qty = 0.0
            sales = 0.0

            if qty_col:
                try:
                    qty = float(sheet.cell(row, qty_col).value or 0)
                except Exception:
                    qty = 0.0

            if sale_col:
                try:
                    sales = float(sheet.cell(row, sale_col).value or 0)
                except Exception:
                    sales = 0.0

            if category_col:
                value = sheet.cell(row, category_col).value
                if value:
                    category_totals[str(value).strip()] += qty

            if brand_col:
                value = sheet.cell(row, brand_col).value
                if value:
                    brand_totals[str(value).strip()] += qty

            if qty > 0 and sales == 0:
                dead_stock += 1
            elif sales >= qty and sales > 0:
                fast_moving += 1
            elif qty > sales:
                slow_moving += 1

        total_items = max(sheet.max_row - header_row, 1)

        risk_score = round(
            ((dead_stock + slow_moving) / total_items) * 100,
            2,
        )

        return {
            "category_summary": dict(
                sorted(
                    category_totals.items(),
                    key=lambda x: x[1],
                    reverse=True,
                )[:10]
            ),
            "brand_summary": dict(
                sorted(
                    brand_totals.items(),
                    key=lambda x: x[1],
                    reverse=True,
                )[:10]
            ),
            "dead_stock_items": dead_stock,
            "fast_moving_items": fast_moving,
            "slow_moving_items": slow_moving,
            "inventory_risk_score": risk_score,
        }
