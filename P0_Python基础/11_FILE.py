# 打开文件
f = open("resource/test.txt", "r", encoding="utf-8")
# 读取文件
content = f.read()
print(content)
# content_list = f.readlines()
# for line in content_list:
#     print(line.strip())
# 关闭文件
f.close()

# 打开文件
f = open("resource/test.txt", "w", encoding="utf-8")
# 写入文件
f.write("Hello World!\n")
# 关闭文件
f.close()

# try...finally 或 with 自动释放资源
with open("resource/test.txt", "a", encoding="utf-8") as f:
    f.write("Hello Python!\n")
