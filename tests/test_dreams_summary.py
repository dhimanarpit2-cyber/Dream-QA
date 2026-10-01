"""Dreams Summary test cases."""

import pytest
from playwright.sync_api import expect
from pages.dreams_diary_page import DreamsDiaryPage
from pages.dreams_summary_page import DreamsSummaryPage
from tests.support import tc_ids


class TestDreamsSummary:
    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_SUMMARY_001")
    def test_summary_page_loads_successfully(self, page, test_data):
        summary = DreamsSummaryPage(page)
        summary.goto()
        expect(page).to_have_url(test_data["urls"]["summary"])
        expect(page).to_have_title("Dreams Total")
        expect(summary.heading).to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_SUMMARY_002", "TC_SUMMARY_003", "TC_SUMMARY_004", "TC_SUMMARY_005", "TC_SUMMARY_006")
    def test_summary_metrics_have_expected_values(self, page, test_data):
        summary = DreamsSummaryPage(page)
        summary.goto()
        metrics = summary.get_all_metrics()
        assert metrics["goodDreams"] == test_data["summary"]["goodDreams"]
        assert metrics["badDreams"] == test_data["summary"]["badDreams"]
        assert metrics["totalDreams"] == test_data["summary"]["totalDreams"]
        assert metrics["dreamsThisWeek"] == test_data["summary"]["dreamsThisWeek"]
        assert metrics["recurringDreams"] == test_data["summary"]["recurringDreams"]

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_SUMMARY_007", "TC_SUMMARY_008")
    def test_summary_rows_and_recurring_count(self, page, test_data):
        summary = DreamsSummaryPage(page)
        summary.goto()
        expect(summary.good_dreams_row).to_be_visible()
        expect(summary.bad_dreams_row).to_be_visible()
        expect(summary.total_dreams_row).to_be_visible()
        expect(summary.dreams_this_week_row).to_be_visible()
        expect(summary.recurring_dreams_row).to_be_visible()

        diary = DreamsDiaryPage(page)
        diary.goto()
        diary_rows = diary.get_dream_rows()
        recurring_count = len(diary.get_unique_recurring_names(diary_rows))

        summary.goto()
        recurring_metric = summary.get_metric_value("Recurring Dreams")
        assert recurring_count == int(test_data["summary"]["recurringDreams"])
        assert recurring_metric == test_data["summary"]["recurringDreams"]
