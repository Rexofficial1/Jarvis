"""
Command executor for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from analysis.excel.analyzer import ExcelAnalyzer


class CommandExecutor:

    def __init__(self, excel: ExcelAnalyzer) -> None:
        self._excel = excel

    def execute(self, command: dict) -> str:

        if command.get("intent") != "analyze_document":
            return "Unknown command."

        workbook = Path(command["target"])

        if not workbook.exists():
            return f"Workbook not found: {workbook}"

        result = self._excel.analyze(str(workbook))

        workbook_type = result["workbook_type"]

        if workbook_type == "daily_sales":
            return self._daily_sales_report(workbook, result)

        return self._inventory_report(workbook, result)

    def _daily_sales_report(self, workbook, result):

        analysis = result["analysis"]

        lines = []

        lines.append("=" * 60)
        lines.append("JARVIS DAILY SALES REPORT")
        lines.append("=" * 60)
        lines.append("")

        lines.append(f"Workbook      : {workbook.name}")
        lines.append(f"Sheet         : {result['sheet']}")
        lines.append(f"Header Row    : {result['header_row']}")
        lines.append(f"Confidence    : {result['confidence']}%")
        lines.append("")

        lines.append("EXECUTIVE SUMMARY")
        lines.append("-" * 60)
        lines.append(f"Days Analysed       : {analysis['rows']}")
        lines.append(f"Total Sales         : {analysis['total_sales']:,.2f}")
        lines.append(f"Average Daily Sales : {analysis['average_daily_sales']:,.2f}")
        lines.append("")

        best_day = analysis.get("best_day")
        worst_day = analysis.get("worst_day")

        if best_day:
            lines.append(
                f"Best Day            : {best_day['date']} ({best_day['sales']:,.2f})"
            )
        else:
            lines.append("Best Day            : N/A")

        if worst_day:
            lines.append(
                f"Lowest Day          : {worst_day['date']} ({worst_day['sales']:,.2f})"
            )
        else:
            lines.append("Lowest Day          : N/A")

        lines.append("")

        lines.append("OUTLET RANKING")
        lines.append("-" * 60)

        for i, (outlet, value) in enumerate(analysis["ranking"], start=1):
            pct = analysis["contribution"].get(outlet, 0)
            lines.append(
                f"{i:>2}. {outlet:<12} {value:>12,.2f}   ({pct:>6.2f}%)"
            )

        return "\n".join(lines)

    def _inventory_report(self, workbook, result):

        inventory = result["analysis"]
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
