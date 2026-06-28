# 非交互、非常简单的入门示例（少于 20 行）
print("Hello World!！")
name = "Python"
print(f"欢迎，{name}！")
a, b = 5, 7
print(f"{a} + {b} = {a + b}")
colors = ["红", "绿", "蓝"]
print("颜色列表：", ", ".join(colors))
for i, c in enumerate(colors, 1):
    print(f"{i}. {c}")
