"""Cross-page consistency tests."""

import pytest
from pages.dreams_diary_page import DreamsDiaryPage
from pages.dreams_summary_page import DreamsSummaryPage
from tests.support import tc_ids


class TestCrossPageConsistency:
    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_XPAGE_001", "TC_XPAGE_002", "TC_XPAGE_003", "TC_XPAGE_004", "TC_XPAGE_005")
    def test_diary_data_matches_summary_metrics(self, page):
        diary = DreamsDiaryPage(page)
        diary.goto()
        diary_rows = diary.get_dream_rows()

        good_count = diary.count_dream_type(diary_rows, "Good")
        bad_count = diary.count_dream_type(diary_rows, "Bad")
        recurring_count = len(diary.get_unique_recurring_names(diary_rows))

        summary = DreamsSummaryPage(page)
        summary.goto()
        metrics = summary.get_all_metrics()

        assert len(diary_rows) == int(metrics["totalDreams"])
        assert good_count == int(metrics["goodDreams"])
        assert bad_count == int(metrics["badDreams"])
        assert recurring_count == int(metrics["recurringDreams"])
        assert int(metrics["goodDreams"]) + int(metrics["badDreams"]) == int(metrics["totalDreams"])
