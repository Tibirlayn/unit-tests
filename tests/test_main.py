from src.main import check_age, check_auth, get_cost
import pytest

# Проверка возраста
@pytest.mark.parametrize(
    'age,expected',
    (
        (18, 'Доступ разрешён'),
        (17, 'Доступ запрещён'),
        (20, 'Доступ разрешён'),
        (0, 'Доступ запрещён'),
        (60, 'Доступ разрешён'),
        (5, 'Доступ запрещён'),
     )
)
def test_check_age(age, expected):
    assert check_age(age) == expected, \
    f'Не возможно определить возраст {age}'

# Проверка логина и пароля
@pytest.mark.parametrize(
        'login,password,expected',
        (
            ('admin', 'password', 'Добро пожаловать'),
            ('admin', 'password1123', 'Доступ ограничен'),
            ('admin123', 'password', 'Доступ ограничен'),
            ('qwerty', 'qwerty', 'Доступ ограничен'),
        )
)
def test_check_auth(login, password, expected):
    assert check_auth(login, password) == expected, \
    f'Не правильный рультат с логином = {login} и паролем {password}'

# Стоимость доставки
@pytest.mark.parametrize(
    'weight,expected',
    (
        (10 , 'Стоимость доставки: 200 руб.'),
        (11 , 'Стоимость доставки: 500 руб.'),
        (5 , 'Стоимость доставки: 200 руб.'),
        (500 , 'Стоимость доставки: 500 руб.'),
        (3 , 'Стоимость доставки: 200 руб.'),
        (20 , 'Стоимость доставки: 500 руб.'),
        (8 , 'Стоимость доставки: 200 руб.'),
        (100_000 , 'Стоимость доставки: 500 руб.'),
    )
)
def test_get_cost(weight, expected):
    assert get_cost(weight) == expected, \
    f'Не возможно определить стоимость доставки {weight}'