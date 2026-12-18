# 练习 2_http_request.py 前运行启用接口
import openpyxl
from flask import Flask, jsonify, request
import pymysql

app = Flask(__name__)
app.json.ensure_ascii = False

# 数据库配置
DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': '123456',
    'database': 'testdb',
    'charset': 'utf8mb4',
    'cursorclass': pymysql.cursors.DictCursor
}

# student 表非空字段
REQUIRED_HEADERS = ['name', 'sex', 'age', 'class']

def get_db_connection():
    return pymysql.connect(**DB_CONFIG)

# 1. 获取所有学生接口
# 请求地址：http://127.0.0.1:5000/api/students
@app.route('/api/students', methods=['GET'])
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify({"code": 200, "message": "success", "data": students})


# 2. 根据学生ID查询学生信息
# 请求地址：http://127.0.0.1:5000/api/getStuBYid?id=1
@app.route('/api/getStuBYid', methods=['GET'])
def get_stu_by_id():
    # 1. 获取 query 参数中的 id (例如 ?id=1)
    stu_id = request.args.get('id')

    # 2. 参数校验：如果没传 id 或者 id 不是数字
    if not stu_id or not stu_id.isdigit():
        return jsonify({
            "code": 400,
            "message": "参数错误：请提供合法的学生ID（正整数）",
            "data": None
        }), 400 # 400 Bad Request

    conn = None
    try:
        # 3. 连接数据库查询
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        sql = "SELECT id, name, sex, age, class FROM student WHERE id = %s"
        cursor.execute(sql, (stu_id,))
        student = cursor.fetchone() # 只查一条数据

        # 4. 业务逻辑判断：查不到数据 vs 查到数据
        if not student:
            # 查无此人
            return jsonify({
                "code": 404,
                "message": f"查询失败：未找到 ID 为 {stu_id} 的学生信息",
                "data": None
            }), 404 # 404 Not Found
        else:
            # 查询成功
            return jsonify({
                "code": 200,
                "message": "查询成功",
                "data": student
            }), 200 # 200 OK

    except Exception as e:
        # 5. 异常捕获：数据库连不上、SQL 语句写错等
        print(f"数据库异常: {e}")
        return jsonify({
            "code": 500,
            "message": "服务器内部错误，请稍后再试",
            "data": None
        }), 500 # 500 Internal Server Error

    finally:
        # 6. 确保无论成功失败，数据库连接都能关闭
        if conn:
            cursor.close()
            conn.close()


# 3. 添加学生信息
@app.route('/api/addStu', methods=['POST'])
def add_stu():
    # 1. 提取参数
    name = request.form.get('name')
    sex = request.form.get('sex')
    age_str = request.form.get('age')   # 注：表单接收到的全是字符串
    stu_class = request.form.get('class')

    # 2. 必填项校验
    if not all([name, sex, age_str, stu_class]):
        return jsonify({
            "code": 400,
            "message": "参数错误：name, sex, age, class 均为必填项"
        }), 400

    # 类型校验
    try:
        age = int(age_str)
    except ValueError:
        return jsonify({"code": 400, "message": "参数错误：age 必须是整数"}), 400

    if sex not in ['男', '女']:
        return jsonify({"code": 400, "message": "参数错误：sex 必须是男/女"}), 400

    conn = None
    try:
        # 3. 连接数据库执行插入
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()

        # 使用参数化查询，防止 SQL 注入
        sql = "INSERT INTO student (name, sex, age, class) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (name, sex, age, stu_class))

        # 提交事务（不 commit 数据不会真正写入数据库）
        conn.commit()

        # 获取这条插入记录的自增 ID
        new_id = cursor.lastrowid

        # 4. 组装新增的学生信息，用于返回
        new_student = {
            "id": new_id,
            "name": name,
            "sex": sex,
            "age": age,
            "class": stu_class
        }

        # 5. 返回成功响应 (RESTful 规范中，新增成功一般用 HTTP 201 Created)
        return jsonify({
            "code": 201,
            "message": "添加成功",
            "data": new_student
        }), 201

    except Exception as e:
        # 如果发生异常，回滚事务
        if conn:
            conn.rollback()
        print(f"数据库异常: {e}")
        return jsonify({"code": 500, "message": "服务器内部错误，添加失败"}), 500

    finally:
        if conn:
            cursor.close()
            conn.close()


# 4. 修改学生信息
@app.route('/api/putStu', methods=['PUT'])
def put_stu():
    if not request.is_json:
        return jsonify({"code": 400, "message": "请求失败：请使用 JSON 格式传参"}), 400

    data = request.get_json()
    stu_id = data.get('id')

    # 1. 校验 ID 是否合法
    if not stu_id or not isinstance(stu_id, int):
        return jsonify({"code": 400, "message": "参数错误：必须提供合法的学生 ID (整数)"}), 400

    conn = None
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()

        # 2. 先检查该学生是否存在
        cursor.execute("SELECT * FROM student WHERE id = %s", (stu_id,))
        student = cursor.fetchone()

        if not student:
            return jsonify({"code": 404, "message": f"修改失败：未找到 ID 为 {stu_id} 的学生"}), 404

        # 3. 提取并校验需要更新的字段
        update_fields = []
        update_values = []

        if 'name' in data:
            update_fields.append("name = %s")
            update_values.append(data['name'])

        if 'sex' in data:
            if data['sex'] not in ['男', '女']:
                return jsonify({"code": 400, "message": "参数错误：sex 必须是男/女"}), 400
            update_fields.append("sex = %s")
            update_values.append(data['sex'])

        if 'age' in data:
            if not isinstance(data['age'], int):
                return jsonify({"code": 400, "message": "参数错误：age 必须是整数"}), 400
            update_fields.append("age = %s")
            update_values.append(data['age'])

        if 'class' in data:
            update_fields.append("class = %s")
            update_values.append(data['class'])

        # 如果什么都没传，直接返回原数据
        if not update_fields:
            return jsonify({"code": 400, "message": "参数错误：未提供任何需要修改的字段"}), 400

        # 4. 动态拼接 SQL 执行更新
        sql = f"UPDATE student SET {', '.join(update_fields)} WHERE id = %s"
        update_values.append(stu_id)  # 把 id 放到参数列表最后

        cursor.execute(sql, tuple(update_values))
        conn.commit()

        # 5. 再次查询，返回修改后的完整信息
        cursor.execute("SELECT id, name, sex, age, class FROM student WHERE id = %s", (stu_id,))
        updated_student = cursor.fetchone()

        return jsonify({
            "code": 201,
            "message": "修改成功",
            "data": updated_student
        }), 201

    except Exception as e:
        if conn:
            conn.rollback()
        print(f"数据库异常: {e}")
        return jsonify({"code": 500, "message": "服务器内部错误，修改失败"}), 500

    finally:
        if conn:
            cursor.close()
            conn.close()

# 5. 删除学生信息
@app.route('/api/deleteStu', methods=['DELETE'])
def delete_stu():
    # 1. 获取并校验 Query 参数 id
    stu_id = request.args.get('id')

    if not stu_id or not stu_id.isdigit():
        return jsonify({"code": 400, "message": "参数错误：请提供合法的学生 ID (正整数)"}), 400

    conn = None
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()

        # 2. 删除前先查询：因为要求返回被删除的信息，且需要判断是否404
        cursor.execute("SELECT id, name, sex, age, class FROM student WHERE id = %s", (stu_id,))
        student = cursor.fetchone()

        if not student:
            return jsonify({"code": 404, "message": f"删除失败：未找到 ID 为 {stu_id} 的学生"}), 404

        # 3. 执行删除 (由于外键约束 ON DELETE CASCADE，对应的成绩也会被自动删掉)
        cursor.execute("DELETE FROM student WHERE id = %s", (stu_id,))
        conn.commit()

        # 4. 返回成功响应和被删除的学生信息
        return jsonify({
            "code": 200,
            "message": "删除成功",
            "data": student
        }), 200    # 改成 204：请求成功，但不返回任何数据

    except Exception as e:
        if conn:
            conn.rollback()
        print(f"数据库异常: {e}")
        return jsonify({"code": 500, "message": "服务器内部错误，删除失败"}), 500

    finally:
        if conn:
            cursor.close()
            conn.close()

# 6. 文件上传数据批量添加学生信息
@app.route('/api/addStuByFile', methods=['POST'])
def add_stu_by_file():
    # ========== 1. 文件校验 ==========
    file = request.files.get('file')

    try:
        workbook = openpyxl.load_workbook(file)
        worksheet = workbook["Sheet1"]
    except Exception:
        return jsonify({
            "code": 400,
            "message": "文件校验未通过：文件无法打开"
        }), 400

    # 读取表头
    headers = [cell.value.strip() for cell in worksheet[1]]
    # 表头字段应包含所有非空字段
    if not all(field in headers for field in REQUIRED_HEADERS):
        return jsonify({
            "code": 400,
            "message": "文件校验未通过：字段不完整"
        }), 400

    # ========== 2. 读取数据（通过 zip 打包，构造字段-字段值字典） ==========
    cases = []
    for row in worksheet.iter_rows(min_row=2, values_only=True):
        row_dict = dict(zip(headers, row))
        cases.append(row_dict)

    workbook.close()

    # ========== 3. 逐行字段校验（规则与 addStu 保持一致） ==========
    errors = []
    valid_cases = []
    for offset, case in enumerate(cases, start=2):    # offset从2开始，与行号保持一致
        name = case.get('name')
        sex = case.get('sex')
        age_str = case.get('age')
        stu_class = case.get('class')

        row_errors = []

        # 必填项校验
        if not all([name, sex, age_str, stu_class]):
            row_errors.append("name, sex, age, class 均为必填项")
        else:
            # 类型校验
            try:
                age = int(age_str)
            except (ValueError, TypeError):
                row_errors.append("age 必须是整数")

            # 性别校验
            if sex not in ['男', '女']:
                row_errors.append("sex 必须是男/女")

        if row_errors:
            errors.append({
                "row": offset,
                "errors": row_errors
            })
        else:
            valid_cases.append({
                "name": name,
                "sex": sex,
                "age": age,
                "class": stu_class
            })

    # ========== 4. 有任意错误行 -> 整体不导入 ==========
    if errors:
        return jsonify({
            "code": 400,
            "message": f"数据校验未通过，共 {len(errors)} 行有误，本次未导入任何数据",
            "data": {
                "total": len(cases),
                "errors": errors
            }
        }), 400

    # ========== 5. 全部通过 -> 批量插入 ==========
    conn = None
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()

        sql = "INSERT INTO student (name, sex, age, class) VALUES (%s, %s, %s, %s)"
        inserted = []
        for case in valid_cases:
            cursor.execute(sql, (case['name'], case['sex'], case['age'], case['class']))
            inserted.append({
                "id": cursor.lastrowid,
                "name": case['name'],
                "sex": case['sex'],
                "age": case['age'],
                "class": case['class']
            })

        conn.commit()

        return jsonify({
            "code": 201,
            "message": f"导入成功，共 {len(inserted)} 条",
            "data": {
                "total": len(cases),
                "students": inserted
            }
        }), 201

    except Exception as e:
        if conn:
            conn.rollback()
        print(f"数据库异常: {e}")
        return jsonify({"code": 500, "message": "服务器内部错误，添加失败"}), 500

    finally:
        if conn:
            cursor.close()
            conn.close()


if __name__ == '__main__':
    app.run(debug=True, port=8009)