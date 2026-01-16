import pytest
from playwright.sync_api import sync_playwright
from config.config import Config
from pages.login import LoginPage


@pytest.fixture()
def page():
    """Фикстура для создания Playwright page с переходом на страницу логина"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=Config.HEADLESS)
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(Config.DEFAULT_TIMEOUT)

        # Переход на страницу тестирования
        page.goto(Config.BASE_URL)

        yield page

        context.close()
        browser.close()


@pytest.fixture()
def authenticated_page(page):
    """Фикстура для авторизованного пользователя"""
    login_page = LoginPage(page)
    login_page.authorization()
    yield page


@pytest.fixture()
def browser_context():
    """Фикстура для создания контекста браузера (для множественных страниц)"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=Config.HEADLESS)
        context = browser.new_context()

        yield context

        context.close()
        browser.close()
