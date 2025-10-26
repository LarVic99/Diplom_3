import sys 
sys.path.append('..')

import allure
from locators.authorization_locators import *
from pages.base_page import *

class AuthorizationPage(BasePage):

    @allure.step("Выполнение авторизации")
    def authorization(self, email, password):
        self.set_element(AuthorizationLocators.Email_Field, email) # Заполняем email
        self.set_element(AuthorizationLocators.Password_Field, password) # Заполняем password
        self.click_on_element(AuthorizationLocators.Login_Button) # Нажимаем кнопку Войти
