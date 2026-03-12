"""
数据类型的转换
"""
# 整型转换
print(int(1.23))
print(int(True))
print(int("-5"))
# print(int("6.66"))

# 转浮点型
print(float(False))
print(float("5"))
print(float("5.55"))

# 转字符串str()
print(str(True), type(str(True)))
print(str(3.5))

# 转布尔型bool()
print(bool(1))  # T
print(bool(0))  # F
print(bool(-1))  # T
print(bool(2))  # 非零就是True
print(bool(0.0))  # F

print(bool('0'))  # T
print(bool('3'))  # T
print(bool(' '))  # T
print(bool(''))  # F 相当于none
print(bool(None))  # F
print(bool('None'))  # T
