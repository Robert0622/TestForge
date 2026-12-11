# TestForge

## 用法 / Usage

`textutil.slugify` 将任意字符串规范化为 URL slug：转小写，非字母数字字符替换为短横线 `-`，合并连续短横线并去掉首尾短横线。

```python
from textutil import slugify

slugify("Hello World")   # "hello-world"
slugify("你好 world")    # "world"
slugify("Hello, World!") # "hello-world"
```
