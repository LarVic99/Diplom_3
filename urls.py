import sys 
sys.path.append('..')

# Ссылки для тестирования сайта
class URLs:
    URL_STELLAR_BURGERS = 'https://stellarburgers.education-services.ru/' # Главная страница сайта STELLARBURGERS
    URL_ORDERS = f'{URL_STELLAR_BURGERS}feed' # Лента заказов
    URL_LOGIN = f'{URL_STELLAR_BURGERS}login' # Страница логина
