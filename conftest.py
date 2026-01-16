import pytest
import allure
from playwright.sync_api import sync_playwright
from config.config import Config
from pages.login import LoginPage
from utilities.logger import Logger, NetworkLogger


@pytest.fixture()
def network_logger():
    """Фикстура для создания NetworkLogger"""
    return NetworkLogger(enabled=True, log_static=False)


@pytest.fixture()
def page(network_logger, request):
    """
    Фикстура для создания Playwright page с переходом на страницу
    Автоматически логирует сетевой трафик и шаги теста
    """
    test_name = request.node.name
    Logger.add_start_step(test_name)
    network_logger.clear()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=Config.HEADLESS)
        context = browser.new_context()
        page = context.new_page()
        page.set_default_timeout(Config.DEFAULT_TIMEOUT)
        # Подключаем перехват сетевого трафика
        page.on("request", network_logger.log_request)
        page.on("response", network_logger.log_response)
        page.goto(Config.BASE_URL)
        try:
            yield page
        finally:
            url = page.url if page else "Unknown"
            # Логирование завершения теста и сетевого трафика
            Logger.add_network_logs(network_logger)
            Logger.add_failed_requests_summary(network_logger)
            Logger.add_end_step(url, test_name)
            context.close()
            browser.close()
            allure.attach(
                network_logger.format_logs(),
                name="network_logs",
                attachment_type=allure.attachment_type.TEXT)


@pytest.fixture()
def authenticated_page(page):
    """Фикстура для авторизованного пользователя"""
    login_page = LoginPage(page)
    login_page.authorization()
    yield page


@pytest.fixture()
def browser_context(network_logger):
    """Фикстура для создания контекста браузера (для множественных страниц)"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=Config.HEADLESS)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()
