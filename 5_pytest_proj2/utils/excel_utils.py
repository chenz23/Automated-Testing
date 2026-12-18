# 读取测试数据

import openpyxl


def read_excel():
    # 打开 excel 文件
    workbook = openpyxl.load_workbook("./utils/data.xlsx")

    # 选择工作表
    worksheet = workbook["Sheet1"]

    # 读取数据: 通过 zip 打包, 构造参数字典
    data = []
    keys = [cell.value for cell in worksheet[2]]    # 读取表的第 2 行
    for row in worksheet.iter_rows(min_row=3, values_only=True):    # 从第 3 行开始读，只拿值
        # row 读取到的是字符串，而不是 dict 类型
        data.append(dict(zip(keys, row)))

    # 关闭 excel 文件
    workbook.close()

    return data