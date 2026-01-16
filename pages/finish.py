import logging
import allure
from playwright.sync_api import Page, expect
from base.Base import BasePage
from config.config import Config
from config.urls import URLs

logger = logging.getLogger(__name__)


class FinishPage(BasePage):
    """Класс для работы со страницей завершения"""

    def __init__(self, page: Page):
        super().__init__(page)

    # Methods
    def finish(self):
        with allure.step("Финиш"):
            self.get_current_url()
            self.assert_url(Config.BASE_URL + URLs.CHECKOUT_COMPLETE)
            self.get_screenshot()
