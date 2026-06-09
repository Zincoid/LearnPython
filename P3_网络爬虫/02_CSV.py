# with open("data/01.csv", "w", encoding="utf-8") as f:
#     f.write("id,name,age,gender,hobby\n")
#     f.write("{},{},{},{},{}\n".format(0, "张三", 18, "男", "'football,code'"))
#     f.write("{},{},{},{},{}\n".format(1, "李四", 19, "女", "basketball"))
#     f.write("{},{},{},{},{}\n".format(2, "王五", 20, "男", "swimming"))
#     f.write("{},{},{},{},{}\n".format(3, "赵六", 21, "女", "running"))
#
# with open("data/01.csv", "r", encoding="utf-8") as f:
#     for line in f:  # f.readlines()
#         print(line.strip())

import csv

with open("data/02.csv", "w", encoding="utf-8") as f:
    writer = csv.DictWriter(f, ["id", "name", "age", "gender", "hobby"])
    writer.writeheader()
    writer.writerow({"id": 0, "name": "张三", "age": 18, "gender": "男", "hobby": "football,code"})
    writer.writerow({"id": 1, "name": "李四", "age": 19, "gender": "女", "hobby": "basketball"})
    writer.writerow({"id": 2, "name": "王五", "age": 20, "gender": "男", "hobby": "swimming"})
    writer.writerow({"id": 3, "name": "赵六", "age": 21, "gender": "女", "hobby": "running"})

with open("data/02.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
