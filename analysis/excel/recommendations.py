"""
AI-style Inventory Recommendation Engine.
"""

from __future__ import annotations


class RecommendationEngine:

    def generate(
        self,
        inventory: dict,
        quality: dict,
        supply_chain: dict,
    ) -> list[str]:

        recommendations = []

        if inventory.get("out_of_stock_items", 0) > 0:
            recommendations.append(
                "Replenish out-of-stock items immediately."
            )

        if inventory.get("low_stock_items", 0) > 0:
            recommendations.append(
                "Review low-stock products for replenishment."
            )

        if supply_chain.get("dead_stock_items", 0) > 0:
            recommendations.append(
                "Plan liquidation or promotions for dead stock."
            )

        if supply_chain.get("slow_moving_items", 0) > 100:
            recommendations.append(
                "Investigate slow-moving inventory and optimize purchasing."
            )

        if quality.get("missing_barcodes", 0) > 0:
            recommendations.append(
                "Complete missing barcode information."
            )

        if quality.get("missing_articles", 0) > 0:
            recommendations.append(
                "Complete missing article information."
            )

        if quality.get("negative_qty", 0) > 0:
            recommendations.append(
                "Correct negative stock quantities."
            )

        risk = supply_chain.get("inventory_risk_score", 0)

        if risk >= 30:
            recommendations.append(
                "Inventory risk is HIGH. Immediate management review recommended."
            )
        elif risk >= 15:
            recommendations.append(
                "Inventory risk is MODERATE. Monitor inventory closely."
            )
        else:
            recommendations.append(
                "Inventory health is within acceptable limits."
            )

        return recommendations

