"""
Business Alert Engine
"""

from __future__ import annotations


class AlertEngine:

    @staticmethod
    def sales_alerts(daily_sales):

        alerts = []

        if not daily_sales:
            return alerts

        values = [day["sales"] for day in daily_sales]

        average = sum(values) / len(values)

        for day in daily_sales:

            sales = day["sales"]

            if sales == 0:
                alerts.append({
                    "level": "warning",
                    "type": "zero_sales",
                    "message": f"No sales on {day['date']}"
                })

            elif sales >= average * 1.50:
                alerts.append({
                    "level": "info",
                    "type": "sales_spike",
                    "message": (
                        f"Sales spike on {day['date']} "
                        f"({sales:,.2f})"
                    )
                })

            elif sales <= average * 0.50 and sales > 0:
                alerts.append({
                    "level": "warning",
                    "type": "sales_drop",
                    "message": (
                        f"Sales dropped on {day['date']} "
                        f"({sales:,.2f})"
                    )
                })

        return alerts
