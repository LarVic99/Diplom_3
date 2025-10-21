import sys 
sys.path.append('..')

import allure

from locators.main_locators import *
from pages.base_page import *

from data import *
from urls import *

class MainPage(BasePage):

    @allure.step('Нажатие на кнопку Конструктор')
    def click_constructor_button(self):
        self.click_on_element(MainLocators.Constructor_Button)

    @allure.step('Проверка нахождения на главной странице')
    def check_on_main_page(self):
        return self.check_page_url() == URLs.URL_STELLAR_BURGERS

    @allure.step('Нажатие на кнопку Лента заказов')
    def click_lenta_button(self):
        self.click_on_element(MainLocators.Lenta_Button)

    @allure.step('Проверка нахождения на странице заказа')
    def check_on_order_page(self):
        return self.check_page_url() == URLs.URL_ORDERS

    @allure.step('Нажатие на ингредиент {type}')
    def click_ingredient(self, type):
        self.click_on_element(MainLocators.ingredient(type))
    
    @allure.step('Проверка показа окна с деталями')
    def check_details_displayed(self):
        self.wait_for_element_visible(MainLocators.Ingredient_Details)
        return self.check_displayed_element(MainLocators.Ingredient_Details)
    
    @allure.step('Нажатие на кнопку Закрыть окно с деталями')
    def click_close_ingredient_button(self):
        self.wait_for_element_clickable(MainLocators.Ingredient_Close_Button)
        self.click_on_element(MainLocators.Ingredient_Close_Button)
    
    @allure.step('Проверка закрытия окна с деталями')
    def check_details_hidden(self):
        self.wait_for_element_hide(MainLocators.Ingredient_Details)
        return not self.check_displayed_element(MainLocators.Ingredient_Details)
    
    @allure.step('Добавить Ингредиент {type} в бургер')
    def add_ingredient(self, type):
        self.wait_for_element_visible(MainLocators.ingredient(type))
        self.drag_and_drop_element(MainLocators.ingredient(type), MainLocators.Busket_Burger)
  
    @allure.step('Проверить счетчик ингредиента {type}')
    def check_ingredient_counter(self, type):
        counter = self.get_text_from_element(MainLocators.ingredient_counter(type))
        return counter
    
    @allure.step('Нажатие на кнопку Создать заказ')
    def click_create_order_button(self):
        self.click_on_element(MainLocators.Create_Order_Button)

    @allure.step('Дождаться оверлея')
    def wait_overlay_visible(self):
        self.wait_for_element_visible(MainLocators.Order_Overlay)

    @allure.step('Дождаться скрытия оверлея')
    def wait_overlay_hidden(self):
        self.wait_for_element_hide(MainLocators.Order_Overlay)

    @allure.step('Прочитать номер заказа')
    def get_order_number(self):
        return self.get_text_from_element(MainLocators.Order_Number)

    @allure.step('Закрыть окно создания заказа')
    def click_close_order_button(self):
        self.wait_for_element_clickable(MainLocators.Order_Close_Button)
        self.click_on_element(MainLocators.Order_Close_Button)

    @allure.step('Дождаться закрытия окна заказа')
    def wait_order_hidden(self):
        self.wait_for_element_hide(MainLocators.Order_Number)

    @allure.step('Проверка закрытия окна создания заказа')
    def check_order_hidden(self):
        return not self.check_displayed_element(MainLocators.Order_Number)
