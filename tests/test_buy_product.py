import allure
from pages.main import MainPage
from pages.cart import CartPage
from pages.client import ClientPage
from pages.payment import PaymentPage
from pages.finish import FinishPage

class TestBuyProduct:
    @allure.description("Тест покупки 1 продукта")
    def test_buy_product_1(authenticated_page):
        @allure.step("Выбираем и добавляем в корзину 1 продукт")
        main_page = MainPage(authenticated_page)
        main_page.select_product(1)


    @allure.description("Тест покупки 2 продукта")
    def test_buy_product_2(authenticated_page):
        @allure.step("Выбираем и добавляем в корзину 2 продукт")
        main_page = MainPage(authenticated_page)
        main_page.select_product(2)


    @allure.description("Прохождение полного флоу покупки 3 продукта")
    def test_full_buy_product_3(authenticated_page):
        @allure.step("Выбираем и добавляем в корзину 3 продукт")
        main_page = MainPage(authenticated_page)
        main_page.select_product(3)

        @allure.step("Подтверждаем добавление продукта в корзину")
        cart_page = CartPage(authenticated_page)
        cart_page.confirmation_product()

        @allure.step("Заполняем информацию клиента")
        client_page = ClientPage(authenticated_page)
        client_page.input_information()

        @allure.step("Проходим оплату")
        payment_page = PaymentPage(authenticated_page)
        payment_page.payment()

        @allure.step("Подтверждаем оплату")
        finish_page = FinishPage(authenticated_page)
        finish_page.finish()
