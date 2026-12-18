# 简单的测试实现
from demo import character_role

class TestCharacter:
    def test_a(self):
        print(character_role("father"))

    def test_b(self):
        print(character_role("son"))

    def test_c(self):
        print(character_role("servant"))

    def test_d(self):
        print(character_role("friend"))


