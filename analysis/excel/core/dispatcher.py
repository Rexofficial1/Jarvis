"""
Workbook analyzer dispatcher.
"""

from __future__ import annotations

from ..inventory import InventoryAnalyzer
from ..daily_sales import DailySalesAnalyzer


class AnalyzerDispatcher:

    def dispatch(
        self,
        workbook_type: str,
    ):

        workbook_type = workbook_type.lower()

        if workbook_type == "inventory":
            return InventoryAnalyzer()

        if workbook_type == "daily_sales":
            return DailySalesAnalyzer()

        #
        # Future analyzers
        #

        if workbook_type == "allocation":
            return InventoryAnalyzer()

        if workbook_type == "master":
            return InventoryAnalyzer()

        #
        # Fallback
        #

        return InventoryAnalyzer()
