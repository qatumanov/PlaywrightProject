import logging
import allure
from playwright.sync_api import Page, expect
from base.Base import BasePage
from locators.login_locs import LoginLocators
from locators.common_locs import CommonLocators
from utilities.Data import TestData as TD

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    """Класс для работы со страницей логина"""

    def __init__(self, page: Page):
        super().__init__(page)

    # Getters
    def get_error_text(self):
        """Получить текст ошибки"""
        error = self.page.locator(LoginLocators.ERROR_MESSAGE)
        expect(error).to_be_visible()
        return error.text_content()

    def get_username(self):
        return self.page.locator(LoginLocators.USERNAME_INPUT)

    def get_password(self):
        return self.page.locator(LoginLocators.PASSWORD_INPUT)

    def get_login_button(self):
        return self.page.locator(LoginLocators.LOGIN_BUTTON)

    def get_main_label(self):
        return self.page.locator(CommonLocators.PAGE_TITLE)

    # Actions
    def input_username(self, username):
        self.get_username().fill(username)
        logger.debug("Input user_name")

    def input_password(self, password):
        self.get_password().fill(password)
        logger.debug("Input password")

    def click_login_button(self):
        self.get_login_button().click()
        logger.debug("Click login")

    def clear_username(self):
        self.get_username().clear()

    def clear_pass(self):
        self.get_password().clear()

    # Methods
    def authorization(self):
        with allure.step("Авторизация"):
            self.get_current_url()
            self.input_username(TD.standard_cred)
            self.input_password(TD.password_cred)
            self.click_login_button()
            self.assert_word(self.get_main_label(), "Products")
