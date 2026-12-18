import subprocess
import pytest

if __name__ == '__main__':
    # pytest.main(["-vs", "test_runner_3.py"])
    pytest.main(["-vs", "test_runner_4.py", "--alluredir", "./report/json_report", "--clean-alluredir"])

    # 需要一定时间间隔等待中间结果生成到本地，然后运行报告生成，不可同时运行
    # subprocess.run(命令) 相当于在 cmd 执行命令
    subprocess.run("allure generate ./report/json_report -o ./report/html_report --clean", shell=True)
