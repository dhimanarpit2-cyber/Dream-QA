"""Page object for the Dreams Summary page."""

import re
from playwright.sync_api import Page
from pages.base_page import BasePage


class DreamsSummaryPage(BasePage):
    """Actions and information available on the Dreams Summary page."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.heading = page.get_by_role("heading", name="Dreams Summary")
        self.table = page.get_by_role("table")
        self.good_dreams_row = page.get_by_role("row", name=re.compile("Good Dreams"))
        self.bad_dreams_row = page.get_by_role("row", name=re.compile("Bad Dreams"))
        self.total_dreams_row = page.get_by_role("row", name=re.compile("Total Dreams"))
        self.dreams_this_week_row = page.get_by_role("row", name=re.compile("Dreams This Week"))
        self.recurring_dreams_row = page.get_by_role("row", name=re.compile("Recurring Dreams"))

    def goto(self) -> None:
        self.page.goto(self.dream_data["urls"]["summary"])

    def get_metric_value(self, label: str) -> str:
        # Playwright Python accepts a regular expression object for name matching.
        import re
        row = self.page.get_by_role("row", name=re.compile(label))
        return row.get_by_role("cell").last.inner_text().strip()

    def get_all_metrics(self) -> dict[str, str]:
        return {
            "goodDreams": self.get_metric_value("Good Dreams"),
            "badDreams": self.get_metric_value("Bad Dreams"),
            "totalDreams": self.get_metric_value("Total Dreams"),
            "dreamsThisWeek": self.get_metric_value("Dreams This Week"),
            "recurringDreams": self.get_metric_value("Recurring Dreams"),
        }
