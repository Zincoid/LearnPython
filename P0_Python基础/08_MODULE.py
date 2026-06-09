# import 模块名 (as 别名)
# from 模块名 import 功能名[变量/函数/方法/类] (as 别名)
# from 模块名 import *

# import 包名.模块名
# from 包名 import 模块名/*
# from 包名.模块名 import 功能名/*

# import my_module.my_func
# my_module.my_func.print_hello()

# from my_module import my_func
# my_func.print_hello()

from my_module import *  # 以该方式导入包下所有模块需在__init__.py中添加__all__属性
my_func.print_hello()
my_func.print_bye()

# from my_module.my_func import print_hello
# print_hello()

# from P0_Python基础.my_module.my_func import print_hello
# print_hello()
