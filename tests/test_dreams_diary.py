"""Dreams Diary test cases."""

import re
import pytest
from playwright.sync_api import expect
from pages.dreams_diary_page import DreamsDiaryPage
from tests.support import tc_ids


class TestDreamsDiary:
    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_DIARY_001")
    def test_diary_page_loads_successfully(self, page, test_data):
        diary = DreamsDiaryPage(page)
        diary.goto()
        expect(page).to_have_url(test_data["urls"]["diary"])
        expect(page).to_have_title("Dreams Diary")
        expect(diary.heading).to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_DIARY_002")
    def test_diary_table_has_column_headers(self, page):
        diary = DreamsDiaryPage(page)
        diary.goto()
        expect(diary.table).to_be_visible()
        expect(diary.dream_name_header).to_be_visible()
        expect(diary.days_ago_header).to_be_visible()
        expect(diary.dream_type_header).to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids(
        "TC_DIARY_003", "TC_DIARY_004", "TC_DIARY_005", "TC_DIARY_006",
        "TC_DIARY_007", "TC_DIARY_008", "TC_DIARY_009", "TC_DIARY_010",
        "TC_DIARY_011", "TC_DIARY_012", "TC_DIARY_013", "TC_DIARY_014",
        "TC_DIARY_015", "TC_DIARY_016", "TC_DIARY_017", "TC_DIARY_018",
        "TC_DIARY_019", "TC_DIARY_020", "TC_DIARY_022",
    )
    def test_diary_data_and_recurring_logic(self, page, test_data):
        diary = DreamsDiaryPage(page)
        diary.goto()
        rows = diary.get_dream_rows()

        assert len(rows) == 10
        allowed_types = test_data["allowedDreamTypes"]
        pattern = re.compile(test_data["daysAgoPattern"])

        for row in rows:
            assert row.dream_name
            assert row.days_ago
            assert row.dream_type
            assert row.dream_type in allowed_types
            assert pattern.fullmatch(row.days_ago)

        actual_rows = [row.__dict__ for row in rows]
        assert actual_rows == [
            {
                "dream_name": row["dreamName"],
                "days_ago": row["daysAgo"],
                "dream_type": row["dreamType"],
            }
            for row in test_data["expectedDiaryRows"]
        ]

        assert diary.count_dream_name(rows, "Flying over mountains") == test_data["recurring"]["flyingOverMountains"]
        assert diary.count_dream_name(rows, "Lost in maze") == test_data["recurring"]["lostInMaze"]
        assert diary.get_unique_recurring_names(rows) == [
            "Flying over mountains",
            "Lost in maze",
        ]

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_DIARY_021")
    def test_diary_has_no_extra_rows(self, page):
        diary = DreamsDiaryPage(page)
        diary.goto()
        rows = diary.get_dream_rows()
        assert len(rows) <= 10
        assert len(rows) == 10
