import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.Base import BasePage


class CartPage(BasePage):

    # Locators
    CHECKOUT_BUTTON = (By.XPATH, "//button[@id='checkout']")
    CHECKOUT_LABEL = (By.XPATH, "//span[@class='title']")

    # Getters
    def get_checkout_button(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON))

    def get_checkout_label(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.CHECKOUT_LABEL))

    # Actions
    def click_checkout_button(self):
        self.get_checkout_button().click()
        print("Click on chekout")

    # Methods
    def confirmation_product(self):
        with allure.step("Подтверждение продукта"):
            self.get_current_url()
            self.click_checkout_button()
            self.assert_word(self.get_checkout_label(), "Checkout: Your Information")

