# helpers/allure_helper.py
import json
import allure

def attach_api_call(payload: dict|None, response, url, prefix):
    
    if prefix:
        prefix += " "

    # URL куда стучим
    allure.attach(
        url,
        name=f"{prefix} URL",
        attachment_type=allure.attachment_type.TEXT,
    )

    # Payload - что отправили
    allure.attach(
        json.dumps(payload, indent=2, ensure_ascii=False),
        name=f"{prefix} Payload",
        attachment_type=allure.attachment_type.JSON,
    )

    # ответ статус + тело
    response_to_log = {
        "status_code": response["status_code"],
        "body": response["body"],
    }
    allure.attach(
        json.dumps(response_to_log, indent=2, ensure_ascii=False),
        name=f"{prefix} Response",
        attachment_type=allure.attachment_type.JSON,
    )
