"""
Supply Chain schema mapper.
"""

from __future__ import annotations

from analysis.excel.supply_chain import SUPPLY_CHAIN_FIELDS


class SchemaMapper:

    def map_headers(
        self,
        headers: list[str],
    ) -> dict[str, str]:

        mapping: dict[str, str] = {}

        for header in headers:

            normalized = header.strip().lower()

            for field, aliases in SUPPLY_CHAIN_FIELDS.items():

                if normalized in aliases:

                    mapping[field] = header
                    break

        return mapping
