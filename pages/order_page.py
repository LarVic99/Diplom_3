import sys 
sys.path.append('..')

import allure
from pages.base_page import *
from locators.order_locators import *
from locators.main_locators import *
from data import *

class OrderPage(BasePage):

    @allure.step('Ожидание закрытия оверлея')
    def wait_overlay_hidden(self):
        self.wait_for_element_hide(OrderLocators.Window_Overlay)

    @allure.step('Ожидание загрузки счетчика')
    def wait_counters_loaded(self, counter_type):
        self.wait_for_element_load(OrderLocators.Order_Counter[counter_type])

    @allure.step('Прочитать количество выполненных заказов')
    def get_counter(self, counter_type):
        return self.get_text_from_element(OrderLocators.Order_Counter[counter_type])
        
    @allure.step('Проверяем что заказ в работе')
    def check_order_in_progress(self, order_number):
        self.wait_for_element_load(OrderLocators.order_in_progress(order_number))
        return self.check_displayed_element(OrderLocators.order_in_progress(order_number))
