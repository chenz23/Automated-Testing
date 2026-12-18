import allure
import logging
from config.config import BASE_URL


@allure.step("1.解析请求数据")
def preprocess(case):
    method = case["method"]
    url = BASE_URL + case["path"]
    headers = eval(case["headers"]) if isinstance(case["headers"], str) else None
    params = eval(case["params"]) if isinstance(case["params"], str) else None
    data = eval(case["data"]) if isinstance(case["data"], str) else None
    json = eval(case["json"]) if isinstance(case["json"], str) else None
    file = eval(case["files"]) if isinstance(case["files"], str) else None

    request_data = {
        "method": method,
        "url": url,
        "headers": headers,
        "params": params,
        "data": data,
        "json": json,
        "files": file
    }

    logging.info(f"1.解析请求数据: {request_data}")
    allure.attach(f"{request_data}", name="解析结果", attachment_type=allure.attachment_type.TEXT)
    return request_data