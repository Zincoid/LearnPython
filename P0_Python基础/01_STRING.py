print("A" "B")

name = "Zincoid"
age = 23

print(name + " " + str(age))
print("Name: %s, Age: %s" % (name, age))  # 字符串格式化 方式1
print(f"Name: {name}, Age: {age}")  # 字符串格式化 方式2 (推荐)

f = 1.2345
print(f"{f:.3f}")
