import allure
import jsonpath
import logging
from utils.send_requests import send_jdbc_requests


def json_extract(case, res, exData):
    if case["jsonExData"]:
        with allure.step("4.JSON提取"):
            for key, value in eval(case["jsonExData"]).items():
                value = jsonpath.jsonpath(res.json(), value)[0]
                exData[key] = value
            logging.info(f"4.JSON提取, 依据字段{case["jsonExData"]}提取, 全局变量为 {exData}")


def jdbc_extract(case, exData):
    if case["sqlExData"]:
        with allure.step("4.JDBC提取"):
            for key, value in eval(case["sqlExData"]).items():
                exData[key] = send_jdbc_requests(value)
            logging.info(f"4.JDBC提取, 依据字段{case["sqlExData"]}提取, 全局变量为 {exData}")
