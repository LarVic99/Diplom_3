import sys 
sys.path.append('..')

from selenium.webdriver.common.by import By 
from data import *

class MainLocators:
    
    # Основная страница
    Login_Button = (By.XPATH, '//button[contains(@class, "button_button_type_primary")]') # Кнопка 'Войти в аккаунт'
    Create_Order_Button = (By.XPATH, '//button[contains(text(), "Оформить заказ")]') # Кнопка 'Оформить заказ'
    
    Constructor_Button = (By.XPATH, '//a[contains(@class, "AppHeader_header__link") and @href = "/"]') # Кнопка 'Конструктор'
    Lenta_Button = (By.XPATH, '//a[contains(@class, "AppHeader_header__link") and @href = "/feed"]') # Кнопка 'Лента заказов'
    Busket_Burger = (By.XPATH, '//ul[@class="BurgerConstructor_basket__list__l9dp_"]/parent::section') # Локатор 'корзины' Бургер-конструктора
    
    #Локаторы внутри ингридиента
    Ingredient_Details = (By.XPATH, '//h2[contains(@class,"text_type_main-large")]') # Надпись 'Детали ингредиента'
    Ingredient_Close_Button = (By.XPATH, '//h2[contains(@class,"text_type_main-large")]/parent::div/parent::div/button[contains(@class, "close")]') # Кнопка 'Закрыть окно' в "Детали ингредиента"
    
    # Локаторы создания заказа
    Order_Overlay = (By.XPATH, '//img[contains(@class, "loading")]/parent::div') # 'Оверлей' создания заказа
    Order_Number = (By.XPATH, '//h2[contains(@class,"text_type_digits-large")]') # Номер заказа
    Order_Close_Button = (By.XPATH, '//h2[contains(@class,"text_type_digits-large")]/parent::div/parent::div/button[contains(@class, "close")]') # Кнопка 'Закрыть окно' в "Идентификатор заказа"
        
    # Локатор Ингредиента
    @staticmethod
    def ingredient(id):
        ingredient = (By.XPATH, f'//a[@href="/ingredient/{id_hash[id]}"]')
        return ingredient
    
    # Локатор счетчика Ингредиента
    @staticmethod
    def ingredient_counter(id):
        counter = (By.XPATH, f'//a[@href="/ingredient/{id_hash[id]}"]/div[contains(@class,"counter")]/p[contains(@class,"counter")]')
        return counter
