import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from base.Base import BasePage
from utilites.Data import TestData as TD
from utilites.logger import Logger


class LoginPage(BasePage):

    url = "https://www.saucedemo.com/"

    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.XPATH, "//h3[@data-test='error']")
    MAIN_LABEL = (By.XPATH, "//span[@class='title']")

    # Getters
    def get_error_text(self, timeout=1):
        try:
            return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text
        except TimeoutException:
            raise

    def get_username(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.USERNAME_INPUT))

    def get_password(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.PASSWORD_INPUT))

    def get_login_button(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.LOGIN_BUTTON))

    def get_main_label(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.MAIN_LABEL))

    # Actions
    def input_username(self, username):
        self.get_username().send_keys(username)
        print("Input user_name")

    def input_password(self, password):
        self.get_password().send_keys(password)
        print("Input password")

    def click_login_button(self):
        self.get_login_button().click()
        print("Click login")

    def clear_username(self):
        self.get_username().clear()

    def clear_pass(self):
        self.get_password().clear()

    # Methods
    def authorization(self):
        with allure.step("Авторизация"):
            Logger.add_start_step(method="authorization")
            self.get_current_url()
            self.input_username(TD.standard_cred)
            self.input_password(TD.password_cred)
            self.click_login_button()
            self.assert_word(self.get_main_label(), "Products")
            Logger.add_end_step(url=self.driver.current_url, method="authorization")
