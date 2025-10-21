import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from selenium import webdriver

from data import *
from urls import *
from locators.main_locators import *
from pages.authorization_page import *


# Фикстура инициализации драйвера
@pytest.fixture(params=["Chrome", "Firefox"]) 
def driver(request):
    if request.param == "Chrome":
        driver = webdriver.Chrome()
        driver.maximize_window() # Раскрываем на весь экран
    elif request.param == "Firefox":
        driver = webdriver.Firefox()
        driver.maximize_window() # Раскрываем на весь экран
    yield driver
    driver.quit() # Закрываем браузер ВО ВСЕХ ТЕСТАХ !!!

# Фикстура авторизации
@pytest.fixture()
def login(driver):
    driver.get(URLs.URL_LOGIN)
    auth_page = AuthorizationPage(driver)
    auth_page.authorization(TestData.email, TestData.password)
    auth_page.wait_for_element_load(MainLocators.Busket_Burger)
    return driver
