# 用于展示夹具fixture的作用
import pytest

from demo import character_role

""" 夹具的参数
scope: 作用域
    function 函数级别, 默认值
    class 类级别
    session [推荐] 会话级别 (一次完整的测试)
autouse: 是否自动使用, False 默认值
"""
@pytest.fixture(scope="session", autouse=True)
def f():
    print("==夹具头==")
    yield
    print("==夹具尾==")


class TestCharacter:
    def test_a(self):
        assert character_role("father") == "Adam"

    def test_b(self):
        assert character_role("son") == ['Caleb', 'Aron']

    def test_c(self):
        assert character_role("servant") == "Lee"

    def test_d(self):
        assert character_role("friend") == "Samuel"