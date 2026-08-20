# helpers/helper_order.py

class HelperOrder:
    
    
# для подмены полей заказа
    @staticmethod
    def prepare_order_payload(base_payload, first_name, last_name, colors):
        
        payload = base_payload.copy()

        if first_name is not None:
            payload["firstName"] = first_name
        if last_name is not None:
            payload["lastName"] = last_name

        if colors is not None:
            payload["color"] = colors
        else:
            payload.pop("color", None) # если нет цвета

        return payload

