text = input()
num = 1

match text:
    case "TEST" if num % 2 == 0:
        print("测试: 偶数")
    case "YES" | "yes":
        print("是")
    case "NO" | "no":
        print("否")
    case _:
        print("No match.")
