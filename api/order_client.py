# api/order_client.py

import requests
import urls

class OrderClient:

    @staticmethod
    def get_orders_response(url, params=None):
       
        resp = requests.get(url, params=params)
        body = resp.json()
        return resp, body
    
    @staticmethod
    def create_order(payload):
        url = urls.ORDERS_CREATE
        resp = requests.post(url, json=payload)
        return {
            "status_code": resp.status_code,
            "body": resp.json(),          
            "url": url,
            "method": "POST",
        }

    @staticmethod
    def cancel_order_by_track(track):
        url = urls.ORDERS_CANCEL
        params = {"track": track}
       
        resp = requests.put(url, params=params)
        
        return {
            "status_code": resp.status_code,
            "body": resp.json(),
            "url": url,
            "params": params,
            "method": "PUT",
        }

