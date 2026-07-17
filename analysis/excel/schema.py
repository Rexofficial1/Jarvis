"""
Excel schema detection.
"""

from __future__ import annotations


CANONICAL_FIELDS = {
    "barcode": [
        "barcode",
        "bar code",
        "sku",
        "item code",
        "ean",
        "ean code",
    ],
    "article": [
        "article",
        "article code",
        "style",
    ],
    "category": [
        "category",
        "main category",
        "sub category",
    ],
    "brand": [
        "brand",
        "brand code",
    ],
    "current_qty": [
        "current qty",
        "current quantity",
        "current",
        "stock",
        "quantity",
        "qty",
    ],
    "sale_qty": [
        "sale",
        "sales",
        "sale qty",
        "sales qty",
        "sold",
    ],
    "balance": [
        "balance",
        "balance qty",
        "closing",
        "closing stock",
    ],
    "cost_price": [
        "cost price",
    ],
    "retail_price": [
        "retail price",
    ],
}


def detect_schema(headers: list[str]) -> dict[str, str]:
    """
    Map worksheet headers to canonical field names.
    """

    mapping: dict[str, str] = {}

    for header in headers:

        normalized = header.strip().lower()

        for field, aliases in CANONICAL_FIELDS.items():

            if normalized in aliases:
                mapping[field] = header
                break

    return mapping
