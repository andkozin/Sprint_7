# data_generator.py
import random
import string

def _generate_random_string(length):
    letters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(letters) for _ in range(length))

# генератор
def get_courier_payload() -> dict:
    
    return {
        "login": _generate_random_string(10),
        "password": _generate_random_string(10),
        "firstName": _generate_random_string(10)
    }
# payload с изменённым полем если нет удаляем поле
def modify_payload_for_field(base_payload, field_name, field_value):
    
    modified = base_payload.copy()
    if field_value is None:
        modified.pop(field_name, None)
    else:
        modified[field_name] = field_value
    return modified
