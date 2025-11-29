import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.Base import BasePage
from utilites.Data import TestData as TD


class ClientPage(BasePage):

    # Locators
    FIRST_NAME = (By.XPATH, "//input[@id='first-name']")
    LAST_NAME = (By.XPATH, "//input[@id='last-name']")
    POST_CODE = (By.XPATH, "//input[@id='postal-code']")
    CONTINUE_BUTTON = (By.XPATH, "//input[@id='continue']")
    OVERVIEW_LABEL = (By.XPATH, "//span[@class='title']")

    # Getters
    def get_first_name(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.FIRST_NAME))

    def get_last_name(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.LAST_NAME))

    def get_post_code(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.POST_CODE))

    def get_continue_button(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.CONTINUE_BUTTON))

    def get_overview_label(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.OVERVIEW_LABEL))

    # Actions
    def input_first_name(self, first_name):
        self.get_first_name().send_keys(first_name)
        print("Input first_name")

    def input_last_name(self, last_name):
        self.get_last_name().send_keys(last_name)
        print("Input last_name")

    def input_post_code(self, post_code):
        self.get_post_code().send_keys(post_code)
        print("Input last_name")

    def click_continue_button(self):
        self.get_continue_button().click()
        print("Click on continue")

    # Methods
    def input_information(self):
        with allure.step("Полностью заполняем информацию"):
            self.get_current_url()
            self.input_first_name(TD.first_name)
            self.input_last_name(TD.last_name)
            self.input_post_code(TD.post_code)
            self.click_continue_button()
            self.assert_word(self.get_overview_label(), "Checkout: Overview")
