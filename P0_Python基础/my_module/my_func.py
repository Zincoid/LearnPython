__all__ = ['print_hello', 'NAME']  # 指定 import * 导入的功能

NAME = "Zincoid"
PI = 3.1415926

def print_hello():
    print("Hello_Python")

def print_bye():
    print("Bye_Python")

print(__name__)  # 当前模块名
if __name__ == '__main__':
    print_hello()
    print_bye()
