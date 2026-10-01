"""Page object for the Dream Portal home page."""

import time
from playwright.sync_api import Page
from pages.base_page import BasePage
from pages.dreams_diary_page import DreamsDiaryPage
from pages.dreams_summary_page import DreamsSummaryPage


class HomePage(BasePage):
    """Actions and information available on the home page."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.loading_text = page.get_by_text("Loading your dream portal...")
        self.dream_portal_heading = page.get_by_role(
            "heading", level=1, name="Dream Portal"
        )
        self.explore_subtitle = page.get_by_text("Explore your dream journey")
        self.my_dreams_button = page.get_by_role("button", name="My Dreams")
        self.dreams_stat = page.get_by_text("Dreams", exact=True)
        self.days_stat = page.get_by_text("Days", exact=True)

    def goto_fresh(self) -> None:
        """Open the home page without waiting for the loading animation to finish."""
        self.page.goto(self.base_url, wait_until="commit")

    def goto_and_wait_for_portal(self) -> None:
        """Open the page and wait until the real portal is visible."""
        self.page.goto(self.base_url)
        self.dream_portal_heading.wait_for(state="visible", timeout=5000)

    def wait_for_loading_to_finish(self) -> None:
        self.dream_portal_heading.wait_for(state="visible", timeout=5000)

    def open_my_dreams_tabs(self) -> tuple[DreamsDiaryPage, DreamsSummaryPage]:
        """Click My Dreams and identify the two newly opened tabs by URL."""
        context = self.page.context
        pages_before = set(context.pages)

        self.my_dreams_button.click()

        deadline = time.time() + 10
        new_pages: list[Page] = []

        while time.time() < deadline:
            new_pages = [p for p in context.pages if p not in pages_before]
            has_diary = any("dreams-diary" in p.url for p in new_pages)
            has_summary = any("dreams-total" in p.url for p in new_pages)
            if len(new_pages) >= 2 and has_diary and has_summary:
                break
            time.sleep(0.1)

        for popup in new_pages:
            popup.wait_for_load_state("domcontentloaded")

        diary_popup = next((p for p in new_pages if "dreams-diary" in p.url), None)
        summary_popup = next((p for p in new_pages if "dreams-total" in p.url), None)

        if diary_popup is None or summary_popup is None:
            urls = ", ".join(p.url for p in new_pages)
            raise RuntimeError(f"Expected diary and summary tabs. Got: {urls}")

        return DreamsDiaryPage(diary_popup), DreamsSummaryPage(summary_popup)
