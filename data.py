
# data.py

#Курьер создание
COURIER_CREATE_SUCCESS_STATUS = 201 # создание курьера и без firstName
COURIER_CREATE_RESPONSE_OK_FIELD = "ok" # создание курьера ответ и без firstName
COURIER_CREATE_RESPONSE_OK_VALUE = True # создание курьера ответ и без firstName

COURIER_CREATE_ERROR_STATUS = 400

COURIER_DUPLICATE_STATUS_CODE = 409 # дубль регистрации
COURIER_DUPLICATE_MESSAGE = "Этот логин уже используется. Попробуйте другой." # тело дубль регистрации

COURIER_MISSING_LOGIN_MSG = "Недостаточно данных для создания учетной записи"
COURIER_MISSING_PASSWORD_MSG = "Недостаточно данных для создания учетной записи"

#Курьер удаление

#Курьер логин - успешный логин
COURIER_LOGIN_SUCCESS_STATUS = 200
COURIER_LOGIN_RESPONSE_ID_FIELD = "id"

COURIER_LOGIN_INVALID_STATUS = 400 # пустое поле логин
COURIER_LOGIN_INVALID_MSG = "Недостаточно данных для входа" # пустое поле логин

COURIER_LOGIN_NOT_FOUND_STATUS = 404 # некорр логин пароль
COURIER_LOGIN_ACCOUNT_NOT_FOUND_MSG = "Учетная запись не найдена" # некорр логин пароль

#  Цвета 
COLOR_BLACK = "BLACK"
COLOR_GREY = "GREY"

#Заказы: создание и отмена
ORDER_CREATE_SUCCESS_STATUS = 201
ORDER_CANCEL_SUCCESS_STATUS = 200          
REQUIRED_ORDER_FIELDS = {"id", "track", "status"} # для детального заказа

ORDER_TRACK_GET_BAD_REQUEST_STATUS = 400
INSUFFICIENT_DATA_MESSAGE = "Недостаточно данных для поиска"

EXPECTED_TRACK_FIELD = "track"

# Заказы: список и фильтры
ORDERS_LIST_SUCCESS_STATUS = 200 #
REQUIRED_RESPONSE_FIELDS = {"orders", "pageInfo"} 


#  Для проверки ошибок по несуществующему курьеру
COURIER_NOT_FOUND_CODE = 404
COURIER_NOT_FOUND_PART_1 = "Курьер с идентификатором"
COURIER_NOT_FOUND_PART_2 = "не найден"

ORDER_TRACK_GET_SUCCESS_STATUS = 200


