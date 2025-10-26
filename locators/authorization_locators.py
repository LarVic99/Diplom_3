import sys 
sys.path.append('..')

from selenium.webdriver.common.by import By

class AuthorizationLocators: # Локаторы авторизации
    Email_Field = (By.XPATH, '//input[@type="text"]') # Локатор поля email
    Password_Field = (By.XPATH, '//input[@type="password"]') # Локатор поля password
    Login_Button = (By.XPATH, '//button[contains(@class, "button_button_type_primary")]') # Локатор кнопки Войти
