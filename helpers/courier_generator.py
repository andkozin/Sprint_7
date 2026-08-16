# courier_generator.py
import requests
import random
import string
import urls

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
         
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post(urls.COURIER_CREATE, json=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    # добавил ответ словарем
    if response.status_code == 201:
            return {
                "login": login,
                "password": password,
                "first_name": first_name,
                # Используем понятные имена ключей, которые потом заберет фикстура
                "registration_status": response.status_code,
                "registration_body": response.json(),
               
            }

    return None
    # возвращаем список
    # return login_pass
