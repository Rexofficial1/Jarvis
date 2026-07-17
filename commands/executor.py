"""
Command executor for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from analysis.excel.analyzer import ExcelAnalyzer


class CommandExecutor:

    def __init__(
        self,
        excel: ExcelAnalyzer,
    ) -> None:

        self._excel = excel

    def execute(
        self,
        command: dict,
    ) -> str:

        intent = command.get("intent")

        if intent != "analyze_document":
            return "Unknown command."

        workbook = Path(command["target"])

        if not workbook.exists():
            return f"Workbook not found: {workbook}"

        result = self._excel.analyze(
            str(workbook)
        )

        inventory = result["inventory"]
        quality = result["quality"]
        duplicates = result["duplicates"]
        supply = result["supply_chain"]

        lines = []

        lines.append("=" * 60)
        lines.append("JARVIS INVENTORY REPORT")
        lines.append("=" * 60)
        lines.append("")

        lines.append(f"Workbook : {workbook.name}")
        lines.append(f"Sheet    : {result['sheet']}")
        lines.append("")

        lines.append("Inventory")
        lines.append(f"Rows              : {inventory['rows']}")
        lines.append(f"Current Qty       : {inventory['current_qty']}")
        lines.append(f"Sale Qty          : {inventory['sale_qty']}")
        lines.append(f"Low Stock         : {inventory['low_stock_items']}")
        lines.append(f"Out Of Stock      : {inventory['out_of_stock_items']}")
        lines.append("")

        lines.append("Data Quality")
        lines.append(f"Missing Barcode   : {quality['missing_barcodes']}")
        lines.append(f"Missing Articles  : {quality['missing_articles']}")
        lines.append(f"Negative Qty      : {quality['negative_qty']}")
        lines.append(f"Duplicate Barcode : {duplicates['duplicate_count']}")
        lines.append(f"Health Score      : {quality['health_score']}/100")
        lines.append("")

        lines.append("Supply Chain")
        lines.append(f"Dead Stock        : {supply['dead_stock_items']}")
        lines.append(f"Fast Moving       : {supply['fast_moving_items']}")
        lines.append(f"Slow Moving       : {supply['slow_moving_items']}")
        lines.append(f"Risk Score        : {supply['inventory_risk_score']}%")
        lines.append("")

        lines.append("Recommendations")

        for item in result["recommendations"]:
            lines.append(f"- {item}")

        return "\n".join(lines)

