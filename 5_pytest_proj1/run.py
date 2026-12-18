# 运行项目测试test_demo_*.py --等价于终端命令行执行
import pytest

if __name__ == '__main__':
    pytest.main(["-vs", "test_demo_6.py"])