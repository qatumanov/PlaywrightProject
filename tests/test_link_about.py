import allure
from pages.main import MainPage


@allure.description("Проверка перехода на страницу 'About'")
def test_link_about(authenticated_page):
    main_page = MainPage(authenticated_page)
    main_page.select_menu_about()
