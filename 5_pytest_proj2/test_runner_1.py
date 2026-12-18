# 数据参数化的项目级应用

import time
import pytest
import requests

ts = int(time.time())
clientName = f"TestUser{ts}"
clientEmail = f"User{ts}@test.com"
print("User:", clientName, clientEmail)

base_url = "https://simple-books-api.click"


register = {
    "method": "post",
    "url": f"{base_url}/api-clients",
    "json": {
        "clientName": clientName,
        "clientEmail": clientEmail
    },
    "headers":{
        "Content-Type": "application/json"
    }
}

orderBook = {
    "method": "post",
    "url": f"{base_url}/orders",
    "json": {
        "bookId": None,
        "customerName": clientName
    },
    "headers": {
        "Authorization": None,
        "Content-Type": "application/json"
    }
}


@pytest.fixture(scope="session")
def get_token():
    res = requests.request(**register)
    print("\n===单次注册账户并获取token===")
    yield res.json().get('accessToken')


class TestRunner:
    # 注册多个用户
    userList = [i for i in range(3)]
    @pytest.mark.parametrize("case", userList)
    def test_register(self, case):
        register["json"]["clientName"] = f"TestUser{ts+case}"
        register["json"]["clientEmail"] = f"User{ts+case}@test.com"
        res = requests.request(**register)
        print("注册token:", res.json())
        assert res.status_code == 201

    # 注册 1 次，购书多次
    bookList = [1, 3, 4, 6]
    @pytest.mark.parametrize("case", bookList)
    def test_order_books(self, case, get_token):
        orderBook["json"]["bookId"] = case
        orderBook["headers"]["Authorization"] = f"Bearer {get_token}"
        res = requests.request(**orderBook)
        print("订单信息:", res.json())
        assert res.status_code == 201

