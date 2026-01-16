import logging
import allure
from playwright.sync_api import Page, expect, TimeoutError as PlaywrightTimeoutError
from base.Base import BasePage
from locators.main_locs import MainLocators
from locators.common_locs import CommonLocators
from config.config import Config

logger = logging.getLogger(__name__)


class MainPage(BasePage):
    """Класс для работы с главной страницей"""

    def __init__(self, page: Page):
        super().__init__(page)
        self._product_locators = {
            1: MainLocators.PRODUCT_1,
            2: MainLocators.PRODUCT_2,
            3: MainLocators.PRODUCT_3,
        }

    # Getters
    def get_cart(self):
        return self.page.locator(MainLocators.CART)

    def get_menu_button(self):
        return self.page.locator(MainLocators.MENU_BUTTON)

    def get_about_link(self):
        return self.page.locator(MainLocators.ABOUT_LINK)

    def get_logout_link(self):
        return self.page.locator(MainLocators.LOGOUT_LINK)

    def get_page_title(self):
        return self.page.locator(CommonLocators.PAGE_TITLE)

    # Actions
    def click_product(self, product_id: int):
        locator = self._product_locators.get(product_id)
        if not locator:
            raise ValueError(f"Unknown product_id: {product_id}")
        self.page.locator(locator).click()
        logger.debug(f"Click on product {product_id}")

    def click_cart(self):
        self.get_cart().click()
        logger.debug("Click on cart")

    def click_menu(self):
        self.get_menu_button().click()
        logger.debug("Click on menu")

    def click_about(self):
        self.get_about_link().click()
        logger.debug("Click on about")

    # Methods
    def select_product(self, product_id: int):
        with allure.step(f"Выбор продукта {product_id}"):
            self.get_current_url()
            self.click_product(product_id)
            self.click_cart()
            self.assert_word(self.get_page_title(), "Your Cart")

    def select_menu_about(self):
        with allure.step("Переход в about"):
            self.get_current_url()
            self.click_menu()
            self.click_about()
            self.assert_url(Config.ABOUT_URL)
            self.get_screenshot()

    def logout(self, username):
        with allure.step("Проверка разлогина"):
            try:
                self.get_menu_button().click()
                self.get_logout_link().click()
                logger.info(f"[{username}] Успешный выход")
                return True
            except PlaywrightTimeoutError:
                logger.warning(f"[{username}] Не нашли меню/кнопку...")
                return False
            except Exception as e:
                logger.error(f"[{username}] Неожиданная ошибка при выходе: {e}")
                return False
