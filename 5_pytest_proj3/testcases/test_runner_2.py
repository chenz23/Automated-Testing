# 自动化测试框架2 HTTP/数据库响应断言 + json/数据库提取 + 文件上传
# 需先运行 Software_Testing/app.py
import jsonpath
import pytest
import allure
import pymysql
import requests
from jinja2 import Template
from utils.excel_utils import read_excel


class TestRunner:
    data = read_excel("./data/testSQLdata.xlsx")
    exData = {}

    @pytest.mark.parametrize("case", data)
    def test_case(self, case):
        exData = self.exData
        case = eval(Template(str(case)).render(exData))

        # 初始化 allure 报告 (放在模板渲染之后)
        allure.dynamic.feature(case["feature"])
        allure.dynamic.story(case["story"])
        # allure.dynamic.title(case["title"])
        allure.dynamic.title(f"ID: {case['id']}# {case['title']}")

        method = case["method"]
        url = "http://127.0.0.1:8009/api" + case["path"]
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

        res = requests.request(**request_data)
        # print(res.json())

        # HTTP响应断言
        if case["check"]:
            assert jsonpath.jsonpath(res.json(), case["check"])[0] == case["expected"]
        else:
            assert case["expected"] in res.text

        # 数据库断言
        if case["sql_check"] and case["sql_expected"]:
            conn = pymysql.connect(
                host='127.0.0.1',
                port=3306,
                database='testdb',
                user='root',
                password='123456',
                charset='utf8mb4'
            )

            cur = conn.cursor()
            cur.execute(case["sql_check"])
            result = cur.fetchone()[0]
            cur.close()
            conn.close()

            assert result == case["sql_expected"]

        # JSON提取
        if case["jsonExData"]:
            for key, value in eval(case["jsonExData"]).items():
                value = jsonpath.jsonpath(res.json(), value)[0]
                exData[key] = value

        # 数据库提取
        if case["sqlExData"]:
            for key, value in eval(case["sqlExData"]).items():
                conn = pymysql.connect(
                    host='127.0.0.1',
                    port=3306,
                    database='testdb',
                    user='root',
                    password='123456',
                    charset='utf8mb4'
                )

                cur = conn.cursor()
                cur.execute(value)
                value = cur.fetchone()[0]
                # value = cur.fetchall()
                cur.close()
                conn.close()

                exData[key] = value
                # print(exData)
