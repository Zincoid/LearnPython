import json

user = {
    "name": "Zincoid",
    "age": 23,
    "hobbies": ["coding", "gaming"],
    "description": "你好！"
}

with open("resource/user.json", "w", encoding="utf-8") as f:
    json.dump(
        user,
        f,
        ensure_ascii=False,  # 非ASCII码不转译
        indent=2  # 格式化缩进
    )

with open("resource/user.json", "r", encoding="utf-8") as f:
    user = json.load(f)
    print(type(user), user)
