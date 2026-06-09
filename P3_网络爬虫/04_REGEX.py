import re

regex = r"([a-zA-Z0-9_-]+)@([a-zA-Z0-9_-]+)\.([a-zA-Z0-9_-]+)"  # r: 转义字符无效
str_input = "123@qq.com 456@gmail.com 789@163.com"

res = re.match(regex, str_input)  # 从开头匹配
print(res, res.group(), res.group(0), res.group(1), res.span(), res.start(), res.end())  # Match Object
res = re.search(regex, str_input)  # 任意位置匹配
print(res, res.group(), res.group(0), res.group(1))  # Match Object

regex = r"(\w+)@(\w+)\.(\w+)"
# regex = r"\w+@\w+\.\w+"
str_input = "邮箱是123@qq.com 456@gmail.com 789@163.com"

res = re.findall(regex, str_input)  # 任意位置匹配
print(res)  # list[tuple|str]
res = re.findall(regex, str_input, re.ASCII)  # 任意位置匹配 (re.ASCII: \w 只能匹配指定字符)
print(res)  # list[tuple|str]
