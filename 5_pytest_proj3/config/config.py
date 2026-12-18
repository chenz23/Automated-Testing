# 环境基准地址
BASE_URL = "http://127.0.0.1:8009/api"

# excel格式的测试用例文件配置
EXCEL_FILE = "./data/testSQLdata.xlsx"
SHEET_NAME = "Sheet1"

# mysql配置
DB_HOST = '127.0.0.1'
DB_PORT = 3306
DB_NAME = 'testdb'
DB_USER = 'root'
DB_PASSWORD = '123456'

# mysql资源销毁
SQL = "DELETE FROM student WHERE name='upload';"
