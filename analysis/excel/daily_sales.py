"""
Enterprise Daily Sales Analyzer
"""

from __future__ import annotations

from collections import defaultdict

from .engines.alerts import AlertEngine
from .engines.insights import InsightEngine
from .engines.kpi import KPIEngine


class DailySalesAnalyzer:

    def summarize(
        self,
        sheet,
        mapping,
        header_row=1,
    ):

        headers = {
            str(cell.value).strip().upper(): idx
            for idx, cell in enumerate(sheet[header_row])
            if cell.value is not None
        }

        ignored = {
            "DATE",
            "NET AMOUNT",
        }

        outlet_columns = [
            (name, idx)
            for name, idx in headers.items()
            if name not in ignored
        ]

        date_col = headers.get("DATE")
        amount_col = headers.get("NET AMOUNT")

        if date_col is None or amount_col is None:
            raise ValueError(
                "Daily sales workbook must contain DATE and NET AMOUNT columns."
            )

        outlet_totals = defaultdict(float)
        daily_sales = []

        for row in sheet.iter_rows(
            min_row=header_row + 1,
            values_only=True,
        ):

            if row[date_col] is None:
                continue

            amount = float(row[amount_col] or 0)

            daily_sales.append(
                {
                    "date": row[date_col],
                    "sales": amount,
                }
            )

            for outlet, idx in outlet_columns:
                outlet_totals[outlet] += float(row[idx] or 0)

        sales_values = [d["sales"] for d in daily_sales]

        total_sales = KPIEngine.total(sales_values)
        average_daily = KPIEngine.average(sales_values)
        running_total = KPIEngine.running_total(sales_values)

        for i, value in enumerate(running_total):
            daily_sales[i]["running_total"] = value

        ranking = KPIEngine.rank(outlet_totals)

        contribution = {
            outlet: round(
                KPIEngine.percentage(value, total_sales),
                2,
            )
            for outlet, value in outlet_totals.items()
        }

        best_day = max(
            daily_sales,
            key=lambda d: d["sales"],
            default=None,
        )

        worst_day = min(
            daily_sales,
            key=lambda d: d["sales"],
            default=None,
        )

        analysis = {
            "rows": len(daily_sales),
            "total_sales": total_sales,
            "average_daily_sales": average_daily,
            "running_total": running_total,
            "daily_sales": daily_sales,
            "best_day": best_day,
            "worst_day": worst_day,
            "ranking": ranking,
            "contribution": contribution,
            "outlets": dict(outlet_totals),
        }

        analysis["alerts"] = AlertEngine.sales_alerts(daily_sales)
        analysis["insights"] = InsightEngine.sales_insights(analysis)

        return analysis
