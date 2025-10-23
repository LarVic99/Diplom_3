class TestData:
    email = "zizaz789@gmail.com"
    password = "123vvv"

# Список ингредиентов
ingredients = ['bun', 'sauce', 'filling']

# Хэши ингредиентов: булка, соус, начинка
id_hash = {
    'bun': '61c0c5a71d1f82001bdaaa6d',
    'sauce': '61c0c5a71d1f82001bdaaa72',
    'filling': '61c0c5a71d1f82001bdaaa71'
}

# Поведение счетчиков ингредиентов при добавлении в бургер
summ_ingred = {
    'bun': ['0', '2', '2'],
    'sauce': ['0', '1', '2'],
    'filling': ['0', '1', '2']
}

# Счетчики заказов: за все время и за сегодня
orders_summ = ['all_time', 'today']
