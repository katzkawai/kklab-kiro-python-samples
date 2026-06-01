# /// script
# requires-python = ">=3.11"
# ///
# 01_variables.py - 変数とデータ型

# 基本的なデータ型
integer = 42
floating = 3.14
text = "Hello, Python!"
flag = True
nothing = None

print(type(integer), integer)
print(type(floating), floating)
print(type(text), text)
print(type(flag), flag)
print(type(nothing), nothing)

# 型変換
print(int(3.9))       # 3 (切り捨て)
print(float(10))      # 10.0
print(str(100))       # "100"
print(bool(0), bool(1))  # False, True

# 複数代入
x, y, z = 1, 2, 3
print(x, y, z)

a = b = 10
print(a, b)
