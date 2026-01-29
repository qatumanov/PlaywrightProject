import logging
import allure
from playwright.sync_api import Page, expect
from base.Base import BasePage
from locators.payment_locs import PaymentLocators
from locators.common_locs import CommonLocators

logger = logging.getLogger(__name__)


class PaymentPage(BasePage):
    """Класс для работы со страницей оплаты"""

    def __init__(self, page: Page):
        super().__init__(page)

    # Getters
    def get_finish_button(self):
        return self.page.locator(PaymentLocators.FINISH_BUTTON)
        
    def get_page_title(self):
        return self.page.locator(CommonLocators.PAGE_TITLE)

    # Actions
    def click_finish_button(self):
        self.get_finish_button().click()
        logger.debug("Click on finish")

    # Methods
    def payment(self):
        with allure.step("Проверка флоу оплаты"):
            self.get_current_url()
            self.click_finish_button()
            self.assert_word(self.get_page_title(), "Checkout: Complete!")
