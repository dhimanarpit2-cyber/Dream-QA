"""Home page test cases."""

import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage
from tests.support import tc_ids


class TestHomePage:
    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_HOME_001")
    def test_home_page_loads_successfully(self, page, test_data):
        home = HomePage(page)
        home.goto_and_wait_for_portal()
        expect(page).to_have_url(test_data["urls"]["home"])
        expect(page).to_have_title("Dream Portal")

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_HOME_002")
    def test_initial_loading_animation_is_visible(self, page):
        home = HomePage(page)
        home.goto_fresh()
        expect(home.loading_text).to_be_visible(timeout=2000)

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_HOME_003")
    def test_loading_animation_disappears(self, page):
        home = HomePage(page)
        home.goto_fresh()
        expect(home.loading_text).to_be_hidden(timeout=5000)

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_HOME_004")
    def test_main_portal_content_is_visible(self, page):
        home = HomePage(page)
        home.goto_and_wait_for_portal()
        expect(home.dream_portal_heading).to_be_visible()
        expect(home.explore_subtitle).to_be_visible()
        expect(home.dreams_stat).to_be_visible()
        expect(home.days_stat).to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_HOME_005")
    def test_dream_portal_heading_is_displayed(self, page):
        home = HomePage(page)
        home.goto_and_wait_for_portal()
        expect(home.dream_portal_heading).to_be_visible()

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids("TC_HOME_006")
    def test_my_dreams_button_is_visible_and_enabled(self, page):
        home = HomePage(page)
        home.goto_and_wait_for_portal()
        expect(home.my_dreams_button).to_be_visible()
        expect(home.my_dreams_button).to_be_enabled()

    @pytest.mark.smoke
    @pytest.mark.critical
    @tc_ids(
        "TC_HOME_007", "TC_HOME_008", "TC_HOME_009", "TC_HOME_010", "TC_HOME_011"
    )
    def test_my_dreams_opens_diary_and_summary_tabs(self, page, test_data):
        home = HomePage(page)
        home.goto_and_wait_for_portal()
        original_url = page.url

        diary, summary = home.open_my_dreams_tabs()

        expect(diary.page).to_have_url(test_data["urls"]["diary"])
        expect(diary.page).to_have_title("Dreams Diary")
        expect(summary.page).to_have_url(test_data["urls"]["summary"])
        expect(summary.page).to_have_title("Dreams Total")
        expect(page).to_have_url(original_url)
