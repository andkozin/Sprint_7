
# urls.py

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"


# Создание курьера
COURIER_CREATE = f"{BASE_URL}/courier"
# Логин курьера
COURIER_LOGIN = f"{BASE_URL}/courier/login"
# URL для удаления 
COURIER_DELETE_BASE = f"{BASE_URL}/courier"

# Создание заказа
ORDERS_CREATE = f"{BASE_URL}/orders"
# Список заказов  courierId 
ORDERS_LIST = f"{BASE_URL}/orders"
# Поиск заказа по треку
ORDERS_TRACK = f"{BASE_URL}/orders/track"

# Отмена заказа через track
ORDERS_CANCEL = f"{BASE_URL}/orders/cancel"
