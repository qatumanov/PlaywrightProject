import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.Base import BasePage


class PaymentPage(BasePage):

    # Locators
    FINISH_BUTTON = (By.XPATH, "//button[@id='finish']")
    FINISH_LABEL = (By.XPATH, "//span[@class='title']")

    # Getters
    def get_finish_button(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.FINISH_BUTTON))

    def get_finish_label(self):
        return WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.FINISH_LABEL))

    # Actions
    def click_finish_button(self):
        self.get_finish_button().click()
        print("Click on finish")

    # Methods
    def payment(self):
        with allure.step("Провера флоу оплаты"):
            self.get_current_url()
            self.click_finish_button()
            self.assert_word(self.get_finish_label(), "Checkout: Complete!")
