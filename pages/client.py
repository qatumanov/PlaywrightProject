import logging
import allure
from playwright.sync_api import Page, expect
from base.Base import BasePage
from locators.client_locs import ClientLocators
from locators.common_locs import CommonLocators
from utilities.Data import TestData as TD

logger = logging.getLogger(__name__)


class ClientPage(BasePage):
    """Класс для работы со страницей клиента"""

    def __init__(self, page: Page):
        super().__init__(page)

    # Getters
    def get_first_name(self):
        return self.page.locator(ClientLocators.FIRST_NAME)

    def get_last_name(self):
        return self.page.locator(ClientLocators.LAST_NAME)

    def get_post_code(self):
        return self.page.locator(ClientLocators.POST_CODE)

    def get_continue_button(self):
        return self.page.locator(ClientLocators.CONTINUE_BUTTON)

    def get_page_title(self):
        return self.page.locator(CommonLocators.PAGE_TITLE)

    # Actions
    def input_first_name(self, first_name):
        self.get_first_name().fill(first_name)
        logger.debug("Input first_name")

    def input_last_name(self, last_name):
        self.get_last_name().fill(last_name)
        logger.debug("Input last_name")

    def input_post_code(self, post_code):
        self.get_post_code().fill(post_code)
        logger.debug("Input post_code")

    def click_continue_button(self):
        self.get_continue_button().click()
        logger.debug("Click on continue")

    # Methods
    def input_information(self):
        with allure.step("Полностью заполняем информацию"):
            self.get_current_url()
            self.input_first_name(TD.first_name)
            self.input_last_name(TD.last_name)
            self.input_post_code(TD.post_code)
            self.click_continue_button()
            self.assert_word(self.get_page_title(), "Checkout: Overview")
