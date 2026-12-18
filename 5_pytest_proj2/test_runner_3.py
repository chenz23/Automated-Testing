# 增加日志功能

import pytest
import requests
import logging
from utils.excel_utils import read_excel


class TestRunner:
    # 读取测试数据
    data = read_excel()

    @pytest.mark.parametrize("case", data)
    def test_case(self, case):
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

        logging.info(request_data)    # 代替 print() 调试运行过程
        res = requests.request(**request_data)

        assert int(case["expected"]) == res.status_code



