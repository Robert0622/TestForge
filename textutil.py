"""文本工具模块：提供 URL slug 规范化能力。"""

import re


def slugify(text: str) -> str:
    """将任意字符串规范化为 URL slug。

    处理顺序：
    1. 转小写（ASCII 大写字母 A-Z → a-z）；
    2. 每个连续的非字母数字字符段替换为单个短横线 ``-``；
    3. 去掉结果首尾的短横线；
    4. 空字符串返回空字符串。

    「字母数字字符」按 ASCII 定义：``[A-Za-z0-9]``。中文及其它非 ASCII
    字符、空白、标点、下划线等均视为非字母数字字符，替换为 ``-``。
    """
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
