# api/courier_client.py
import requests
import urls
from helpers.data_generator import get_courier_payload # данные из helpers

class CourierClient:

    @staticmethod
    def create(payload):
        url = urls.COURIER_CREATE

        response = requests.post(url, json=payload)
        body = response.json() 

        return {
            "payload": payload,
            "status_code": response.status_code,
            "body": body,
            "url": url,
        }

    @staticmethod
    def register_new_courier_and_return_login_password():
        
        payload = get_courier_payload()
        response = requests.post(urls.COURIER_CREATE, json=payload)
        
        body = response.json() 

        return {
            "payload": payload,
            "status_code": response.status_code,
            "body": body,
        }

    @staticmethod
    def login(payload):
        url = urls.COURIER_LOGIN
        response = requests.post(url, json=payload)
        body = response.json()
        return {
            "url": url,
            "status_code": response.status_code,
            "body": body
        }

    @staticmethod
    def delete(courier_id):
        url = f"{urls.COURIER_DELETE_BASE}/{courier_id}"
        response = requests.delete(url)
        body = response.json() 
        return {
            "url": url,
            "status_code": response.status_code,
            "body": body
        }