"""
Business Insight Engine
"""

from __future__ import annotations


class InsightEngine:

    @staticmethod
    def sales_insights(analysis):

        insights = []

        ranking = analysis.get("ranking", [])
        contribution = analysis.get("contribution", {})
        alerts = analysis.get("alerts", [])

        if ranking:

            top_outlet, _ = ranking[0]

            insights.append({
                "level": "info",
                "message": (
                    f"{top_outlet} is the highest performing outlet "
                    f"({contribution.get(top_outlet, 0):.2f}% of sales)."
                )
            })

            if len(ranking) >= 3:
                top3 = sum(
                    contribution.get(outlet, 0)
                    for outlet, _ in ranking[:3]
                )

                insights.append({
                    "level": "info",
                    "message": (
                        f"Top 3 outlets contribute "
                        f"{top3:.2f}% of total sales."
                    )
                })

            last_outlet, _ = ranking[-1]

            insights.append({
                "level": "warning",
                "message": (
                    f"{last_outlet} is the lowest performing outlet "
                    f"({contribution.get(last_outlet, 0):.2f}% of sales)."
                )
            })

        zero_sales = sum(
            1 for alert in alerts
            if alert["type"] == "zero_sales"
        )

        if zero_sales:
            insights.append({
                "level": "warning",
                "message": (
                    f"{zero_sales} day(s) recorded zero sales."
                )
            })

        return insights
