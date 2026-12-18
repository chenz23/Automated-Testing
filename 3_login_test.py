# 练习接口输入与输出获取，以 simple-books-api 为例

import requests
import time


ts = int(time.time())
clientName = f"TestUser{ts}"
clientEmail = f"User{ts}@test.com"
print("User:", clientName, clientEmail)

base_url = "https://simple-books-api.click"
token = "Bearer <token>"


getBookList = {
    "method": "get",
    "url": f"{base_url}/books",
    "params": {"limit":"5","type":"fiction"},
    "headers": {"Authorization": token}
}


getBook = {
    "method": "get",
    "url": f"{base_url}/books/4",
    "headers": {"Authorization": token}
}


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

orderCheck = {
    "method": "get",
    "url": f"{base_url}/orders",
    "headers": {"Authorization": None}
}

# # 0. 查看图书目录
# res = requests.request(**getBookList)
# print(res.json())
#
# # 0. 查看单本图书详情
# res0 = requests.request(**getBook)
# print(res0.json())

# 1. 注册账号并获取 token
res1 = requests.request(**register)
accessToken = res1.json().get('accessToken')
print("注册响应:", res1.status_code)

# 2. 接收 token 用于下订单
orderBook["json"]["bookId"] = 4
orderBook["headers"]["Authorization"] = f"Bearer {accessToken}"
res2 = requests.request(**orderBook)
print("订单响应:", res2.status_code)
print("订单结果", res2.json())

# 3. 查看订单信息
orderCheck["headers"]["Authorization"] = "Bearer 566a4d5da92673b44d9d70d9d13cb490307cc843b58bf1910167a268180ac9cd"
res3 = requests.request(**orderCheck)
print("订单查看响应:", res3.status_code)
print("订单信息", res3.json())
