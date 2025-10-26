import sys 
sys.path.append('..')

import pytest
import allure
from data import *
from pages.main_page import *

class TestMainPage:

    @allure.title('Проверка перехода при нажатии на "Конструктор"')
    @allure.description('Проверяем, что при нажатии на "Конструктор", происходит переход на главную страницу')
    def test_click_constructor_button_redirect_on_main_page_true(self, login):
        main_page = MainPage(login) # Авторизуемся
        main_page.click_lenta_button() # Нажимаем на "Лента заказов"
        main_page.click_constructor_button() # Нажимаем на "Констуктор"
        assert main_page.check_on_main_page() # Проверяем фактический адрес главной страницы сайта

    @allure.title('Проверка перехода при нажатии на раздел "Лента заказов"')
    @allure.description('Проверяем, что при нажатии на "Ленту заказов", происходит переход на страницу с лентой заказов')
    def test_transition_click_lenta(self, login):
        main_page = MainPage(login) # Авторизуемся
        main_page.click_lenta_button() # Нажимаем на "Лента заказов"
        assert main_page.check_on_order_page() # Проверяем адрес страницы "Лента заказов"

    @allure.title('Проверка появления окна с деталями при нажатии на ингредиент')
    @allure.description('Проверяем, что при нажатии на ингредиент происходит появление окна с деталями')
    @pytest.mark.parametrize('ingredient', ingredients)
    def test_open_ingredient_details(self, login, ingredient):
        main_page = MainPage(login) # Авторизуемся
        main_page.click_ingredient(ingredient) # Нажимаем на игридиент
        assert main_page.check_details_displayed() # Проверяем появление окна с деталями ингридиента

    @allure.title('Проверка закрытия окна с деталями при нажатии на крестик')
    @allure.description('Проверяем, что при нажатии на крестик закрывается окно с деталями')
    @pytest.mark.parametrize('ingredient', ingredients)
    def test_close_ingredient_details(self, login, ingredient):
        main_page = MainPage(login) # Авторизуемся
        main_page.click_ingredient(ingredient) # Нажимаем на игридиент
        main_page.click_close_ingredient_button() # Нажимаем на крестик
        assert main_page.check_details_hidden() # Проверяем закрытие окна с деталями ингридиента

    @allure.title('Проверка закрытия окна с номером заказа при нажатии на крестик')
    @allure.description('Проверяем, что при нажатии на крестик закрывается окно с номером заказа')
    def test_close_order_number(self, login):
        main_page = MainPage(login) # Авторизуемся
        main_page.add_ingredient(ingredients[0]) # Добавляем игридиент в "корзину Бургера"
        main_page.click_create_order_button() # Нажимаем Создать заказ
        main_page.wait_overlay_hidden() # Ждем скрытия оверлея
        main_page.click_close_order_button() #  Жмем кнопку 'Закрыть окно' в "Идентификатор заказа"
        main_page.wait_order_hidden() # Ждем закрытия окна заказа
        assert main_page.check_order_hidden() # Проверяем закрытие окна создания заказа (отсутствие номера заказа)

    @allure.title('Проверка счетчика при добавлении одного ингредиента')
    @allure.description('Проверяем, что количество булок при добавлении изменяется с 0 на 2, а количество соуса и начинки изменяется с 0 на 1')
    @pytest.mark.parametrize('ingredient', ingredients)
    def test_check_ingredient_counter_1(self, login, ingredient):
        main_page = MainPage(login) # Авторизуемся
        counter1 = main_page.check_ingredient_counter(ingredient) # Проверяем количество
        main_page.add_ingredient(ingredient) # Добавляем
        counter2 = main_page.check_ingredient_counter(ingredient) # Опять проверяем количество
        assert counter1 == summ_ingred[ingredient][0] and counter2 == summ_ingred[ingredient][1]

    @allure.title('Проверка счетчика при добавлении более одного ингредиента')
    @allure.description('Проверяем, что количество булок при добавлении не изменяется, а количество соуса и начинки изменяется с 1 на 2')
    @pytest.mark.parametrize('ingredient', ingredients)
    def test_check_ingredient_counter_2(self, login, ingredient):
        main_page = MainPage(login) # Авторизуемся
        main_page.add_ingredient(ingredient) # Добавляем
        counter1 = main_page.check_ingredient_counter(ingredient) # Проверяем количество
        main_page.add_ingredient(ingredient) # Ещё добавляем
        counter2 = main_page.check_ingredient_counter(ingredient) # Опять проверяем количество
        assert counter1 == summ_ingred[ingredient][1] and counter2 == summ_ingred[ingredient][2]
