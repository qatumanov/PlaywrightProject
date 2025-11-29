import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from base.Base import BasePage


class MainPage(BasePage):

    # Locators
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    ABOUT_LINK = (By.XPATH, "//a[@id='about_sidebar_link']")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    PRODUCT_1 = (By.XPATH, "//button[@id='add-to-cart-sauce-labs-backpack']")
    PRODUCT_2 = (By.XPATH, "//button[@id='add-to-cart-sauce-labs-bike-light']")
    PRODUCT_3 = (By.XPATH, "//button[@id='add-to-cart-sauce-labs-bolt-t-shirt']")

    CART = (By.XPATH, "//div[@id='shopping_cart_container']")
    CART_LABEL = (By.XPATH, "//span[@class='title']")

    # Getters
    def get_product_1(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.PRODUCT_1))

    def get_product_2(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.PRODUCT_2))

    def get_product_3(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.PRODUCT_3))

    def get_cart(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.CART))

    def get_menu_button(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.MENU_BUTTON))

    def get_about_link(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.ABOUT_LINK))

    def get_logout_link(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.LOGOUT_LINK))

    def get_cart_label(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.CART_LABEL))

    # Actions
    def click_product_1(self):
        self.get_product_1().click()
        print("Click on product 1")

    def click_product_2(self):
        self.get_product_2().click()
        print("Click on product 2")

    def click_product_3(self):
        self.get_product_3().click()
        print("Click on product 3")

    def click_cart(self):
        self.get_cart().click()
        print("Click on cart")

    def click_menu(self):
        self.get_menu_button().click()
        print("Click on menu")

    def click_about(self):
        self.get_about_link().click()
        print("Click on about")

    # Methods
    def select_product_1(self):
        with allure.step("Выбор 1 продукта"):
            self.get_current_url()
            self.click_product_1()
            self.click_cart()
            self.assert_word(self.get_cart_label(), "Your Cart")

    def select_product_2(self):
        with allure.step("Выбор 2 продукта"):
            self.get_current_url()
            self.click_product_2()
            self.click_cart()
            self.assert_word(self.get_cart_label(), "Your Cart")

    def select_product_3(self):
        with allure.step("Выбор 3 продукта"):
            self.get_current_url()
            self.click_product_3()
            self.click_cart()
            self.assert_word(self.get_cart_label(), "Your Cart")

    def select_menu_about(self):
        with allure.step("Переход в about"):
            self.get_current_url()
            self.click_menu()
            self.click_about()
            self.assert_url("https://saucelabs.com/")
            self.get_screenshot()

    def logout(self, username):
        with allure.step("Проверка разлогина"):
            try:
                self.get_menu_button().click()
                self.get_logout_link().click()
                print(f"[{username}] Успешный выход, готов к следующей итерации")
                return True
            except TimeoutException:
                print(f"[{username}] Не нашли меню/кнопку...")
                return False
            except Exception as e:
                print(f"[{username}] Неожиданная ошибка при выходе из системы: {e}")
                return False
