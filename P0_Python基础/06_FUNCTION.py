from typing import Callable

print("################################### help ###################################")

# out_line()

def out_line(line_type: int) -> None:
    """
    打印分割线
    :param line_type: 线类型
    :return: 无
    """
    if line_type == 1:
        print("-----------------")
    elif line_type == 2:
        print("=================")
    else:
        print("Line type not exist.")

out_line(1)
out_line(2)
out_line(3)
help(out_line)

print("################################### global ###################################")

num = 2

def print_num() -> None:
    global num  # 声明使用全局变量否则局部
    num = 1
    print(num)

print_num()
print(num)

print("################################### args ###################################")

# 先位置参数后关键字参数
def args_test(*args, **kwargs) -> None:  # 不定长位置参数(元组封装) 不定长关键字参数(字典封装)
    print(kwargs.get("print"))
    if kwargs.get("print"):
        print(type(args), args)
        print(type(kwargs), kwargs)
        print(sum(args))
        print(kwargs.get("n"))

args_test(1, 2, 3, n1=4, n2=5, n3=6)
args_test(1, 2, 3, n=4, print=True)

def add(x: int, y: int) -> int:
    return x + y
def sub(x: int, y: int) -> int:
    return x - y
def calc(x: int, y: int, op: Callable[[int, int], int]) -> int:
    return op(x, y)

print(calc(1, 2, add), calc(1, 2, sub))

print("################################### lambda ###################################")

_add = lambda x, y: x + y
_sub = lambda x, y: x - y
print(_add(1, 2), _sub(1, 2))

l = ["BB", "C", "AAA"]
l.sort()
print(l)
l.sort(key=lambda s: len(s), reverse=False)
print(l)
