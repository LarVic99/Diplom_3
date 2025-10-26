import sys 
sys.path.append('..')

from selenium.webdriver.common.by import By 
from data import *

class OrderLocators:

    Order_Feed = (By.XPATH, '//main/div[@class="OrderFeed_orderFeed__2RO_j"]') # Окно Ленты заказаов
    
    Order_Counter = {} # Счетчик 'За все время'
    Order_Counter[orders_summ[0]] = (By.XPATH, '//p[contains(text(), "за все время")]/parent::div/p[contains(@class, "text_type_digits")]')

    Order_Counter[orders_summ[1]]  = (By.XPATH, '//p[contains(text(), "за сегодня")]/parent::div/p[contains(@class, "text_type_digits")]') # Счетчик 'За сегодня'
    
    Window_Overlay = (By.XPATH, '//img[contains(@class, "loading")]/parent::div/div[contains(@class, "overlay")]') # 'Оверлей' окна
       
    # Локатор заказов 'В работе'
    @staticmethod
    def order_in_progress(order_number):
        links = f'//ul[contains(@class,"orderListReady")]/li[contains(text()[2], "{order_number}")]'
        locator = (By.XPATH, links)
        return locator
