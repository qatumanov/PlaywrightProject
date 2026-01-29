import allure
from pages.main import MainPage


class TestLinkAbout:
    @allure.description("Проверка перехода на страницу 'About'")
    def test_link_about(authenticated_page):

        @allure.step("Проверка перехода на страницу 'About'")
        main_page = MainPage(authenticated_page)
        main_page.select_menu_about()
