import logging
import allure
from playwright.sync_api import Page, expect
from base.Base import BasePage
from locators.cart_locs import CartLocators
from locators.common_locs import CommonLocators

logger = logging.getLogger(__name__)


class CartPage(BasePage):
    """Класс для работы со страницей корзины"""

    def __init__(self, page: Page):
        super().__init__(page)

    # Getters
    def get_checkout_button(self):
        """Получить кнопку Checkout"""
        return self.page.locator(CartLocators.CHECKOUT_BUTTON)

    def get_page_title(self):
        """Получить заголовок страницы"""
        return self.page.locator(CommonLocators.PAGE_TITLE)

    # Actions
    def click_checkout_button(self):
        """Клик по кнопке Checkout"""
        self.get_checkout_button().click()
        logger.debug("Click on checkout")

    # Methods
    def confirmation_product(self):
        """Подтверждение продукта и переход к оформлению"""
        with allure.step("Подтверждение продукта"):
            self.get_current_url()
            self.click_checkout_button()
            expect(self.get_page_title()).to_have_text("Checkout: Your Information")
            logger.debug("Assert text good")
