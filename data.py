import sys 
sys.path.append('..')

class TestData:
    email = "zizaz789@gmail.com"
    password = "123vvv"

ingredients = ['bun', 'sauce', 'filling']

# Хэши ингредиентов: булка, соус, начинка
id_hash = {ingredients[0]: '61c0c5a71d1f82001bdaaa6d', ingredients[1]: '61c0c5a71d1f82001bdaaa72', ingredients[2]:'61c0c5a71d1f82001bdaaa71'}

# Поведение счетчиков ингредиентов при добавлении в бургер
summ_ingred = {ingredients[0]: ['0', '2', '2'], ingredients[1]: ['0', '1', '2'], ingredients[2]: ['0', '1', '2']}

# Счетчики заказов: за все время и за сегодня
#order_counters = ['all_time', 'today']
orders_summ = ['all_time', 'today']
