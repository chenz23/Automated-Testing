# 控制执行顺序

import pytest
from demo import character_role


class TestCharacter:
    @pytest.mark.run(order=0)
    def test_a(self):
        assert character_role("father") == "Adam"

    @pytest.mark.run(order=-1)
    def test_b(self):
        assert character_role("son") == ['Caleb', 'Aron']

    @pytest.mark.run(order=1.5)
    def test_c(self):
        assert character_role("servant") == "Lee"

    @pytest.mark.run(order=2)
    def test_d(self):
        assert character_role("friend") == "Samuel"

    def test_e(self):
        assert True