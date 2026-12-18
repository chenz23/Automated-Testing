import pymysql
import pytest
from config.config import *


@pytest.fixture(scope="session", autouse=True)
def destory_data():
    yield

    sql = SQL
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        autocommit=True
    )
    cur = conn.cursor()
    cur.execute(sql)
    cur.close()
    conn.close()

