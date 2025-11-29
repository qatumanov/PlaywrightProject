import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.description("Проверка перехода на страницу 'About'")
def test_link_about(browse):
    with allure.step("Проверяем авторизацию"):
        login_page = LoginPage(browse)
        login_page.authorization()

    with allure.step("Проверяем переход в about"):
        main_page = MainPage(browse)
        main_page.select_menu_about()
