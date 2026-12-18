# 运行app.py后，可以访问接口操作本地数据库

import requests

response = requests.get("http://127.0.0.1:8009/api/students")
response = requests.post("http://127.0.0.1:8009/api/addStu", data={"name": "xixi", "age": 23, "sex": "女", "class": "计算机2班"})
response = requests.delete("http://127.0.0.1:8009/api/deleteStu", params={"id": 29})

kw = {
    "method": "get",     # get/post/put/delete...
    "url": "http://127.0.0.1:8009/api/getStuBYid",
    "params": {"id": 2},
    "data": None,
    "json": None,
    "headers": None
}

response = requests.request(**kw)

# 行解析
print("url:", response.url)
print("状态码:", response.status_code)

# 头解析
print("所有 header 信息:", response.headers)
print("headers 中的指定信息:", response.headers.get("Content-Type"))
print("所有 cookie 信息:", response.cookies)
# 可以通过 item 方法，遍历每个 cookie 的name, value
for name, value in response.cookies.items():
    print(name, value)

# 体解析
print("以文本方式获取响应体:", response.text)
print("把JSON格式的响应体以字典返回:", response.json())