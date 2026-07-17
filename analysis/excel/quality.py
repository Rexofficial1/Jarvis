"""
Workbook data quality scanner.
"""

from __future__ import annotations

from openpyxl.worksheet.worksheet import Worksheet


class QualityScanner:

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

        barcode_col = column("barcode")
        article_col = column("article")
        qty_col = column("current_qty")

        missing_barcodes = 0
        missing_articles = 0
        negative_qty = 0
        empty_rows = 0

        first_data_row = header_row + 1

        total_rows = max(
            sheet.max_row - header_row,
            0,
        )

        for row in range(first_data_row, sheet.max_row + 1):

            barcode = (
                sheet.cell(row, barcode_col).value
                if barcode_col else None
            )

            article = (
                sheet.cell(row, article_col).value
                if article_col else None
            )

            qty = (
                sheet.cell(row, qty_col).value
                if qty_col else None
            )

            if (
                barcode in (None, "")
                and article in (None, "")
                and qty in (None, "")
            ):
                empty_rows += 1
                continue

            if barcode in (None, ""):
                missing_barcodes += 1

            if article in (None, ""):
                missing_articles += 1

            try:
                if qty is not None and float(qty) < 0:
                    negative_qty += 1
            except Exception:
                pass

        deductions = (
            missing_barcodes
            + missing_articles
            + negative_qty
        )

        health_score = max(
            0,
            100 - deductions,
        )

        return {
            "missing_barcodes": missing_barcodes,
            "missing_articles": missing_articles,
            "negative_qty": negative_qty,
            "empty_rows": empty_rows,
            "health_score": health_score,
            "total_rows": total_rows,
        }
