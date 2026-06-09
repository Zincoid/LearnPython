try:
    print("123"[3])
    print(1 / 0)
    print(my_name)
except NameError as e:
    print(f"名字异常: {str(e)}")
except ZeroDivisionError as e:
    print(f"零除异常: {str(e)}")
except Exception as e:
    print(f"捕获异常: {str(e)}")
finally:
    print("释放资源")

def func_1():
    print("func_1 is running...")
    func_2()

def func_2():
    print("func_2 is running...")
    func_3()

def func_3():
    print("func_3 is running...")
    print(1 / 0)

if __name__ == "__main__":
    try:
        func_1()
    except Exception as e:
        print(f"捕获异常: {str(e)}")
