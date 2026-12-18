import jsonpath

res1 = [{'id': 1, 'name': 'The Russian', 'type': 'fiction', 'available': True}, {'id': 3, 'name': 'The Vanishing Half', 'type': 'fiction', 'available': True}]
res2 = {'id': 3, 'entityType': 'BOOK', 'available': True}
res3 = {'accessToken': 'bfe7c5a52761f7a14f6'}

# print(jsonpath.jsonpath(res3, "$.accessToken")[0])


import requests

url = "http://127.0.0.1:8009/api/addStuByFile"

with open("./data/upload.xlsx", "rb") as f:
    files = {"file": ("upload", f)}
    res = requests.post(url, files=files, timeout=30)

print("状态码:", res.status_code)
print("响应:", res.json())
