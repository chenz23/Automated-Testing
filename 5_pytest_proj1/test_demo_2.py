# 前置 / 后置方法, 分组测试装饰器
import pytest
from demo import character_role


# def setup_module():
#     print("setup_module")

class TestCharacter:
    # def setup_class(self):
    #     print("setup_class")

    # def setup_method(self):
    #     print("setup_method")

    @pytest.mark.MY
    def test_a(self):
        assert character_role("father") == "Adam"

    @pytest.mark.MY
    @pytest.mark.HG
    def test_b(self):
        assert character_role("son") == ['Caleb', 'Aron']

    @pytest.mark.HG
    def test_c(self):
        assert character_role("servant") == "Lee"

    @pytest.mark.HG
    def test_d(self):
        assert character_role("friend") == "Samuel"
