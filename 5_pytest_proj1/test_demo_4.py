# 模拟测试报告结果的各种状态

import pytest
from demo import character_role


class TestCharacter:
    def teardown_class(self):
        assert False    # 模拟 Errors

    @pytest.mark.skip
    def test_a(self):
        assert character_role("father") == "Adam"

    @pytest.mark.skipif(condition=True, reason="测试skipif")
    def test_b(self):
        assert character_role("son") == ['Caleb', 'Aron']

    def test_c(self):
        assert character_role("servant") == "Lee"

    def test_d(self):
        assert character_role("friend") == "Samuel"

    def test_e(self):
        assert False    # 模拟 Failed

    @pytest.mark.xfail
    def test_f(self):
        assert False    # 模拟 Expected failures

    @pytest.mark.xfail
    def test_g(self):
        assert 2 > 1    # 模拟 Unexpected passes

    @pytest.mark.flaky(reruns=3)
    def test_h(self):
        assert False 
