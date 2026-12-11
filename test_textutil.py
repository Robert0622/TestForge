import pytest

from textutil import slugify


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello World", "hello-world"),      # 基本 + 空格 + 转小写
        ("HelloWORLD", "helloworld"),        # 转小写
        ("Hello 世界 World", "hello-world"),  # 中英文混合（中文→-、英文保留、合并）
        ("你好 world", "world"),             # 中英文混合（前导中文与空白被去掉）
        ("a@@@b", "a-b"),                    # 连续符号合并
        ("a--b", "a-b"),                     # 连续短横线合并
        ("  Hello World  ", "hello-world"),  # 首尾空白
        ("-Hello-World-", "hello-world"),    # 首尾短横线
        ("hello world!", "hello-world"),     # 尾部标点
        ("café", "caf"),                     # 非 ASCII 字母 → -
        ("abc_123", "abc-123"),              # 下划线视为分隔符
        ("abc123", "abc123"),                # 数字保留
        ("123", "123"),                      # 纯数字保留
        ("   ", ""),                         # 纯空白
        ("@@@", ""),                         # 纯符号
        ("", ""),                            # 空字符串
    ],
)
def test_slugify(text, expected):
    assert slugify(text) == expected
