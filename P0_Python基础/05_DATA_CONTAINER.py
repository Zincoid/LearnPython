print("################################### list ###################################")

l1 = [False, 1, "2"]
del l1[0]
print(l1, l1[0])

l2 = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
l2 = l2[1:5:2]  # [起始索引:结束索引:步长] 左闭右开 步长与索引方向要相同 eg: [-1:-5:-1]
print(l2)

l3 = [3, 2, 1, 0]
l3.append(-1)
print(l3)
l3.insert(1, 4)
print(l3)
l3.remove(2)
print(l3)
i = l3.pop(2)
print(l3, i)
l3.sort()
print(l3)
l3.reverse()
print(l3)

print([*l1, *l2, *l3])  # 解包
print(l1 + l2 + l3)
print(1 in l1, 1 not in l1)

l4 = [i ** 2 for i in range(10)]
print(l4)
l4 = [i for i in l4 if i % 2 == 0]
print(l4)

print("################################### str ###################################")

s = "Hello_Python"

print(s.find("Python"))
print(s.count("o"))
print(s.upper())
print(s.lower())
print(s.split("_"))
print(s.strip("H"))
print(s.replace("Python", "Java"))
print(s.startswith("Hello"))
print(s.endswith("Python"))

print("################################### tuple ###################################")

t1 = ("A", "B", "C", "D", "E", "F", "G", "H", "I", "J")
print(t1[1], t1[-1])
print(t1[1:5:2])
print(t1.count("A"))
print(t1.index("B"))

t2 = ("K",)  # tuple("K")
print(t2)

t3 = 1, 2, 3, 4
a, b, c, d = t3
x, *y, z = t3
print(*t3)
print(a, b, c, d)
print(x, y, z)

a, b = 1, 2
a, b = b, a
print(a, b)

tl = [
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
]
for i, j, k in tl:
    print(i, j, k)

print("################################### set ###################################")

s1 = {"A", "B", "C", "A"}
s2 = set()  # {} 定义字典
print(s1, s2)
s1.clear()
print(s1)

s3 = {1, 2, 3}
s4 = {2, 3, 4}
s3.add(4)
s4.add(5)
print(s3, s4)
s3.remove(3)
print(s3)
i = s4.pop()
print(s4, i)
print(s3.difference(s4), s3 - s4, s4.difference(s3), s4 - s3)
print(s3.union(s4), s3 | s4)
print(s3.intersection(s4), s3 & s4)
print({s for s in s3 if s not in s4})
print([*s3, *s4])

print("################################### dict ###################################")

d = {"Zincoid": 23, "Ray": 18}
print(d)
d["Mizuki"] = 16
print(d)
i = d.pop("Mizuki")
del d["Ray"]
print(d, i)
print(d["Zincoid"], d.get("Zincoid"), d.keys(), d.values(), d.items())
for k, v in d.items():
    print(k, v)
