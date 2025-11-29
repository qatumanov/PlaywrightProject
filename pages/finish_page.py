import allure
from base.Base import BasePage


class FinishPage(BasePage):

    # Methods
    def finish(self):
        with allure.step("Финиш"):
            self.get_current_url()
            self.assert_url("https://www.saucedemo.com/checkout-complete.html")
            self.get_screenshot()
