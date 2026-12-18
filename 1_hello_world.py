# 最简单的接口实现

import uvicorn
from fastapi import FastAPI

"""运行代码后，将url复制到浏览器打开，将端口实现用于前端显示"""
app = FastAPI()

@app.get("/hi")
def hi():
    return {"hello world !"}

@app.get("/add")
def add(a: int, b: int) -> int:
    return a + b

uvicorn.run(app, host="localhost", port=8009)