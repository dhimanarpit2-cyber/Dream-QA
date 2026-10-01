"""Page object for the Dreams Diary page."""

from dataclasses import dataclass
from collections import Counter
import re
from playwright.sync_api import Page
from pages.base_page import BasePage


@dataclass
class DreamRow:
    """One row from the Dreams Diary table."""

    dream_name: str
    days_ago: str
    dream_type: str


class DreamsDiaryPage(BasePage):
    """Actions and information available on the Dreams Diary page."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.heading = page.get_by_role("heading", name="Dreams Diary")
        self.table = page.get_by_role("table")
        self.dream_name_header = page.get_by_role("columnheader", name="Dream Name")
        self.days_ago_header = page.get_by_role("columnheader", name="Days Ago")
        self.dream_type_header = page.get_by_role("columnheader", name="Dream Type")

    def goto(self) -> None:
        self.page.goto(self.dream_data["urls"]["diary"])

    def get_dream_rows(self) -> list[DreamRow]:
        """Read all data rows from the diary table."""
        rows = self.table.get_by_role("row")
        dream_rows: list[DreamRow] = []

        for index in range(rows.count()):
            row = rows.nth(index)
            # Skip the header row.
            if row.get_by_role("columnheader").count() > 0:
                continue

            cells = row.get_by_role("cell")
            dream_rows.append(
                DreamRow(
                    dream_name=cells.nth(0).inner_text().strip(),
                    days_ago=cells.nth(1).inner_text().strip(),
                    dream_type=cells.nth(2).inner_text().strip(),
                )
            )

        return dream_rows

    @staticmethod
    def count_dream_type(rows: list[DreamRow], dream_type: str) -> int:
        return sum(row.dream_type == dream_type for row in rows)

    @staticmethod
    def count_dream_name(rows: list[DreamRow], dream_name: str) -> int:
        return sum(row.dream_name == dream_name for row in rows)

    @staticmethod
    def get_unique_recurring_names(rows: list[DreamRow]) -> list[str]:
        counts = Counter(row.dream_name for row in rows)
        return [name for name, count in counts.items() if count > 1]
