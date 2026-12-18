# 可分组读取测试数据
import openpyxl
from config.config import EXCEL_FILE, SHEET_NAME


def read_excel(file_path=EXCEL_FILE, sheet_name=SHEET_NAME):
    # 打开 excel 文件
    workbook = openpyxl.load_workbook(file_path)

    # 选择工作表
    worksheet = workbook[sheet_name]

    # 读取数据: 通过 zip 打包, 构造参数字典
    data = []
    keys = [cell.value for cell in worksheet[2]]    # 读取表的第 2 行
    for row in worksheet.iter_rows(min_row=3, values_only=True):    # 从第 3 行开始读，只拿值
        # row 读取到的是字符串，而不是 dict 类型
        # is_true 字段标记该测试是否要执行
        case = dict(zip(keys, row))
        if case["is_true"]:
            data.append(case)

    # 关闭 excel 文件
    workbook.close()

    return data
