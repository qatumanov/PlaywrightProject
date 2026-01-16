import os
import datetime
import logging
from playwright.sync_api import Page, expect

logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def get_current_url(self):
        """Method get current url"""
        get_url = self.page.url
        logger.debug(f"Current url: {get_url}")
        return get_url

    def assert_word(self, locator, result):
        """Method assert word"""
        expect(locator).to_have_text(result)
        logger.debug("Assert text good")

    def assert_url(self, result):
        """Method assert url"""
        expect(self.page).to_have_url(result)
        logger.debug("Assert url good")

    def get_screenshot(self):
        """Method for screenshot"""
        now_date = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d.%H.%M.%S")
        name_screenshot = f"screenshot{now_date}.png"
        SCREEN_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screen")
        self.page.screenshot(path=os.path.join(SCREEN_DIR, name_screenshot))
        logger.info(f"Screenshot saved: {name_screenshot}")
