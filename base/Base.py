import time
import datetime


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @classmethod
    def save_screenshot(cls, driver, user):
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        screenshot_name = f"screenshots/{user}_{timestamp}.png"
        driver.save_screenshot(screenshot_name)
        print(f"[{user}] Скриншот сохранен: {screenshot_name}")

    """Method get current url"""
    def get_current_url(self):
        get_url = self.driver.current_url
        print(f"Current url: {get_url}")

    """Method assert word"""
    def assert_word(self, word, result):
        value_word = word.text
        assert value_word == result
        print("Assert text good")

    """Method assert url"""
    def assert_url(self, result):
        get_url = self.driver.current_url
        assert get_url == result
        print("Assert url good")

    """Method for screenshot"""
    def get_screenshot(self):
        now_date = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d.%H.%M.%S")
        name_screenshot = f"screenshot{now_date}.png"
        self.driver.save_screenshot("/home/sergeyt/SeleniumProject/screen/" + name_screenshot)
