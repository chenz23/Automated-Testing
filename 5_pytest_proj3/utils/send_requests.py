import allure
import pymysql
import requests
import logging
from config.config import *

@allure.step("2.发送HTTP请求")
def send_http_requests(request_data):
    res = requests.request(**request_data)
    logging.info(f"2.发送HTTP请求，响应文本:{res.text}")
    return res


def send_jdbc_requests(sql, index=0):
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

    cur = conn.cursor()
    cur.execute(sql)
    result = cur.fetchone()
    cur.close()
    conn.close()

    return result[index]
