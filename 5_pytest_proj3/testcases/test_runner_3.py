# 封装思想
# 需先运行 Software_Testing/app.py
import logging
import pytest
from jinja2 import Template
from utils.excel_utils import read_excel
from utils.allure_utils import allure_init
from utils.preprocess_case import preprocess
from utils.send_requests import send_http_requests
from utils.asserts import http_assert, jdbc_assert
from utils.extractor import json_extract, jdbc_extract


class TestRunner:
    data = read_excel()
    exData = {}

    @pytest.mark.parametrize("case", data)
    def test_case(self, case):
        # 引用全局变量
        exData = self.exData
        # 模板渲染测试用例
        case = eval(Template(str(case)).render(exData))
        # 初始化allure报告
        allure_init(case)
        # 测试用例的描述信息日志
        logging.info(f"0.用例ID:{case["id"]}, 模块:{case["feature"]}, 场景:{case["story"]}, 标题:{case["title"]}")

        # 1.解析数据
        request_data = preprocess(case)
        # 2.发送请求
        res = send_http_requests(request_data)
        # print(res.json())

        # 3.断言
        http_assert(case, res)
        jdbc_assert(case)

        # 4.提取
        json_extract(case, res, exData)
        jdbc_extract(case, exData)

