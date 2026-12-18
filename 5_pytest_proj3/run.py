import subprocess
import pytest

if __name__ == '__main__':
    pytest.main(["-vs", "./testcases/test_runner_3.py"])

    # # 步骤1 生成中间结果
    # pytest.main(["-vs", "./testcases/test_runner_3.py", "--alluredir", "./report/json_report", "--clean-alluredir"])

    # 步骤2 生成报告
    # subprocess.run("allure generate ./report/json_report -o ./report/html_report --clean", shell=True)
