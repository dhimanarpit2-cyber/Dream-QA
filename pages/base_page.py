"""Common functionality shared by all page objects."""

import json
from pathlib import Path
from playwright.sync_api import Page


class BasePage:
    """Base class for all page objects.

    Keeping the application URL here means a tester only needs to change
    data/dream_data.json when the application URL changes.
    """

    def __init__(self, page: Page):
        self.page = page
        data_file = Path(__file__).parent.parent / "data" / "dream_data.json"
        with data_file.open(encoding="utf-8") as file:
            self.dream_data = json.load(file)
        self.base_url = self.dream_data["baseUrl"]
