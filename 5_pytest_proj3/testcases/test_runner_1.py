# 自动化测试框架1 http响应断言 + json提取 + 引用全局变量 + 路径参数处理
import jsonpath
import pytest
import requests
from utils.excel_utils import read_excel
from jinja2 import Template


class TestRunner:
    data = read_excel("./data/testdata.xlsx")
    exData  = {}

    @pytest.mark.parametrize("case", data)
    def test_case(self, case):
        # 引用全局变量
        exData = self.exData
        case = eval(Template(str(case)).render(exData))

        # 核心步骤1: 解析请求数据
        method = case["method"]
        url = "https://simple-books-api.click" + case["path"]
        headers = eval(case["headers"]) if isinstance(case["headers"], str) else None
        params = eval(case["params"]) if isinstance(case["params"], str) else None
        data = eval(case["data"]) if isinstance(case["data"], str) else None
        json = eval(case["json"]) if isinstance(case["json"], str) else None

        request_data = {
            "method": method,
            "url": url,
            "headers": headers,
            "params": params,
            "data": data,
            "json": json
        }

        # 核心步骤2: 发起请求，得到响应结果
        res = requests.request(**request_data)
        # print(res.json())

        # 核心步骤3: 断言
        if case["check"]:
            assert jsonpath.jsonpath(res.json(), case["check"])[0] == case["expected"]
        else:
            assert case["expected"] in res.text

        # 核心步骤4: 提取
        if case["jsonExData"]:
            for key, value in eval(case["jsonExData"]).items():
                value = jsonpath.jsonpath(res.json(), value)[0]
                exData[key] = value
        # print(exData)