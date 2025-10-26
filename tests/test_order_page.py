import sys 
sys.path.append('..')

import allure
import pytest
from pages.main_page import *
from pages.order_page import *
from data import *

class TestOrderPage:
    @allure.title('Проверка увеличения счетчиков заказов при добавлении заказа.')
    @allure.description('Проверяем, что при создании нового заказа счётчик «Выполнено за всё время» и счётчик «Выполнено за сегодня» увеличивается.')
    @pytest.mark.parametrize('counter', orders_summ)
    def test_create_order_counters_true(self, login, counter):
        order_page = OrderPage(login)
        main_page = MainPage(login)        
        main_page.click_lenta_button() # Нажатие на кнопку Лента заказов
        order_page.wait_overlay_hidden() # Ожидание закрытия оверлея
        order_page.wait_counters_loaded(counter) # Ожидание загрузки счетчика
        counter_1 = order_page.get_counter(counter) # Прочитать количество выполненных заказов
        main_page.click_constructor_button() # Нажатие на кнопку Конструктор
        main_page.add_ingredient(ingredients[0])
        main_page.add_ingredient(ingredients[1])
        main_page.add_ingredient(ingredients[2])
        main_page.click_create_order_button() # Клик на кнопку Создать заказ
        main_page.wait_overlay_visible() # Дождаться оверлея
        main_page.wait_overlay_hidden() # Дождаться скрытия оверлея
        main_page.click_close_order_button() # Закрыть окно создания заказа
        main_page.wait_order_hidden()
        main_page.click_lenta_button()
        order_page.wait_overlay_hidden()
        order_page.wait_overlay_hidden()
        order_page.wait_counters_loaded(counter)
        counter_2 = order_page.get_counter(counter)
        assert counter_1 < counter_2

    @allure.title('Проверка появления номера заказа в разделе "В работе".')
    @allure.description('Проверяем, что после оформления заказа - его номер появляется в разделе «В работе».')
    def test_create_order_tracking_true(self, login):
        order_page = OrderPage(login)
        main_page = MainPage(login)        
        main_page.add_ingredient(ingredients[0])
        main_page.add_ingredient(ingredients[1])
        main_page.add_ingredient(ingredients[2])
        main_page.click_create_order_button()
        main_page.wait_overlay_visible() # Дождаться оверлея
        main_page.wait_overlay_hidden()
        order_number = main_page.get_order_number()
        main_page.click_close_order_button()
        main_page.wait_order_hidden()
        main_page.click_lenta_button()
        order_page.wait_overlay_hidden()
        assert order_page.check_order_in_progress(order_number)
