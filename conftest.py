import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


@pytest.fixture()
def browse():
    print("Start test - create driver")
    options = Options()
    options.add_argument("--incognito")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "detach": True
    })
    service = Service()
    url = "https://www.saucedemo.com/"
    driver = webdriver.Chrome(options=options, service=service)
    driver.get(url)

    yield driver

    driver.quit()
    print("Finish test - driver quit")
