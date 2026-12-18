import allure
import jsonpath
import logging
from utils.send_requests import send_jdbc_requests


@allure.step("3.HTTP响应断言")
def http_assert(case, res):
    if case["check"]:
        res = jsonpath.jsonpath(res.json(), case["check"])[0]
        logging.info(f"HTTP响应断言内容: 实际结果<{res}> == 预期结果<{case["expected"]}>")
        assert res == case["expected"]
    else:
        logging.info(f"HTTP响应断言内容: 预期结果<{case["expected"]}> in 实际结果<{res.text}>")
        assert case["expected"] in res.text


def jdbc_assert(case):
    if case["sql_check"] and case["sql_expected"]:
        with allure.step("3.JDBC响应断言"):
            res = send_jdbc_requests(case["sql_check"])
            logging.info(f"JDBC响应断言内容: 实际结果<{res}> == 预期结果<{case["sql_expected"]}>")
            assert res == case["sql_expected"]
