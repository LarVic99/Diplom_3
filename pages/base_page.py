import allure

import sys 
sys.path.append('..')

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from seletools.actions import drag_and_drop


class BasePage:

    def __init__(self, driver): # конструктор класса
        self.driver = driver
        
    @allure.step("Ожидание загрузки элемента")
    def wait_for_element_load(self, locator):
        return WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(locator))
    
    @allure.step("Ожидание видимости элемента")
    def wait_for_element_visible(self, locator):
        WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание когда на элемент можно кликнуть")
    def wait_for_element_clickable(self, locator):
        WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable(locator))

    @allure.step('Ожидание невидимости элемента')
    def wait_for_element_hide(self, locator):
        WebDriverWait(self.driver, 15).until(EC.invisibility_of_element_located(locator))
        WebDriverWait(self.driver, 15).until(EC.invisibility_of_element_located(locator))  
        
    @allure.step("Поиск элемента")
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    @allure.step("Нажатие на элемент")
    def click_on_element(self, locator):
        wait = WebDriverWait(self.driver, 15)
        element = wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    # Дополнительное ожидание для стабильности
        wait.until(lambda driver: element.is_displayed() and element.is_enabled())
        try:
            element.click()
        except Exception as e:
        # Если клик не прошёл, делаем клик через JS (как fallback)
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Заполнение поля")
    def set_element(self, locator, value):
        self.driver.find_element(*locator).send_keys(value)

    @allure.step("Получение текста элемента")
    def get_text_from_element(self, locator):
        return self.driver.find_element(*locator).text
    
    @allure.step('Получить видимость элемента')
    def check_displayed_element(self, locator):
        return self.driver.find_element(*locator).is_displayed()
  
    @allure.step("Проверка URL'")
    def check_page_url(self):
        return self.driver.current_url
        
    @allure.step('Перетаскивание элемента')
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, self.driver.find_element(*source), self.driver.find_element(*target))
