# 数据参数化的项目级应用

import pytest
import requests
from utils.excel_utils import read_excel


class TestRunner:
    # 读取测试数据
    data = read_excel()

    @pytest.mark.parametrize("case", data)
    def test_case(self, case):
        # 数据解析
        method = case["method"]
        url = "https://simple-books-api.click" + case["path"]
        # eval 将字符串转换为 字典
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

        # print(request_data)
        res = requests.request(**request_data)
        print(res.json())

        assert int(case["expected"]) == res.status_code



