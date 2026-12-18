# pymysql 连接数据库的模板

import pymysql

# 1. 创建连接
conn = pymysql.connect(
    host='127.0.0.1',
    port=3306,
    database='testdb',
    user='root',
    password='123456',
    charset='utf8mb4',
    autocommit=True
)

# 2. 创建游标
cur = conn.cursor()

# 3. 核心：执行 sql 语句，并处理结果
sql = "DELETE FROM student WHERE name='hh'"
cur.execute(sql)    # 执行语句
conn.commit()    # 提交

# 处理结果
print(cur.rowcount)    # 打印受影响的行数


# 4. 关闭游标
cur.close()

# 5. 关闭连接
conn.close()