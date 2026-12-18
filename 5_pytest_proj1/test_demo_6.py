# 使用数据参数化的方式批量、动态测试数据
import pytest
from demo import character_role


class TestCharacter:
    dataList = [["father", "Adam"], ["servant", "Lee"], ["friend", "Samuel"]]
    @pytest.mark.parametrize("data", dataList)
    def test_from_list(self, data):
        assert character_role(data[0]) == data[1]

    dataDict = [
        {"role": "father", "character": "Adam"},
        {"role": "servant", "character": "Lee"},
        {"role": "friend", "character": "Samuel"}
    ]
    @pytest.mark.parametrize("data", dataDict)
    def test_from_dict(self, data):
        assert character_role(data["role"]) == data["character"]