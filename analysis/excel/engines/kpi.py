"""
Reusable KPI calculations for business analyzers.
"""

from __future__ import annotations


class KPIEngine:

    @staticmethod
    def average(values):

        values = [v for v in values if v is not None]

        if not values:
            return 0

        return sum(values) / len(values)

    @staticmethod
    def total(values):

        values = [v for v in values if v is not None]

        return sum(values)

    @staticmethod
    def growth(previous, current):

        if previous == 0:
            return 0

        return ((current - previous) / previous) * 100

    @staticmethod
    def percentage(value, total):

        if total == 0:
            return 0

        return (value / total) * 100

    @staticmethod
    def running_total(values):

        running = []

        current = 0

        for value in values:

            current += value

            running.append(current)

        return running

    @staticmethod
    def rank(mapping):

        return sorted(
            mapping.items(),
            key=lambda x: x[1],
            reverse=True,
        )
