import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.cart_page import CartPage
from pages.client_page import ClientPage
from pages.payment_page import PaymentPage
from pages.finish_page import FinishPage


@allure.description("Проверка покупки 1 продукта")
def test_buy_product_1(browse):
    with allure.step("Проверяем авторизацию"):
        login_page = LoginPage(browse)
        login_page.authorization()

    with allure.step("Выбираем 1 продукт, проверяем добавление в корзину"):
        main_page = MainPage(browse)
        main_page.select_product_1()

@allure.description("Проверка покупки 2 продукта")
def test_buy_product_2(browse):
    with allure.step("Проверяем авторизацию"):
        login_page = LoginPage(browse)
        login_page.authorization()

    with allure.step("Выбираем 2 продукт, проверяем добавление в корзину"):
        main_page = MainPage(browse)
        main_page.select_product_2()

@allure.description("Прохождение полного флоу покупки 3 продукта")
def test_full_buy_product_3(browse):
    with allure.step("Проверяем авторизацию"):
        login_page = LoginPage(browse)
        login_page.authorization()

    with allure.step("Выбираем 3 продукт, проверяем добавление в корзину"):
        main_page = MainPage(browse)
        main_page.select_product_3()

    with allure.step("Вводим все данные для подтверждения"):
        cart_page = CartPage(browse)
        cart_page.confirmation_product()

    with allure.step("Заполняем всю информацию о юзере"):
        client_page = ClientPage(browse)
        client_page.input_information()

    with allure.step("Указываем данные для оплаты"):
        payment_page = PaymentPage(browse)
        payment_page.payment()

    with allure.step("Оформляем продукт"):
        finish_page = FinishPage(browse)
        finish_page.finish()
