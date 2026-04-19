# Проверка возраста
def check_age(age: int):
    if age >= 18:
        result = 'Доступ разрешён'
    else:
        result = 'Доступ запрещён'

    return result

# Проверка логина и пароля
def check_auth(login: str, password: str):
    if login == "admin" and password == "password":
        result = "Добро пожаловать"
    else:
        result = "Доступ ограничен"
    return result

# Стоимость доставки
def get_cost(weight: int):
    if weight <= 10:
        result = "Стоимость доставки: 200 руб."
    else:
        result = "Стоимость доставки: 500 руб."
    return result

if __name__ == '__main__':
    # Стоимость доставки
    delivery = get_cost(9)
    assert '200' in delivery, "Стоимость доставки должна быть 200 руб. если вес 9 кг"
    print('Вес посылки 9 кг', delivery)
    delivery = get_cost(12)
    assert '500' in delivery, "Стоимость доставки должна быть 500 руб. если вес 12 кг"
    print('Вес посылки 12 кг', delivery)

    # ------------------------
    # Проверка логина и пароля
    auth = check_auth('user', 'password')
    assert auth == 'Доступ ограничен', f'Получен неверный ответ: {auth}'
    print('Неверный login:', auth)

    auth = check_auth('admin', '123')
    assert auth == 'Доступ ограничен', f'Получен неверный ответ: {auth}'
    print('Неверный password:', auth)

    auth = check_auth('admin', 'password')
    assert auth == 'Добро пожаловать', f'Получен неверный ответ: {auth}'
    print('Верные login, password:', auth)

    # ------------------------
    # Проверка возраста
    auth_age = check_age(10)
    assert auth_age == 'Доступ запрещён', f'Получен неверный ответ: {auth_age}'
    print('Возраст 10:', auth_age)

    auth_age = check_age(20)
    assert auth_age == 'Доступ разрешён',  f'Получен неверный ответ: {auth_age}'
    print('Возраст 20:', auth_age)