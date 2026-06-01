# /// script
# requires-python = ">=3.11"
# ///
# 05_string_ops.py - 文字列操作

s = "  Hello, Python World!  "

# 基本操作
print(s.strip())           # 前後の空白を除去
print(s.lower())           # 小文字
print(s.upper())           # 大文字
print(s.replace("Python", "Beautiful"))

# 検索・判定
print("Python" in s)       # True
print(s.find("Python"))    # インデックス
print(s.count("l"))        # 出現回数

# 分割・結合
words = "apple,banana,cherry".split(",")
print(words)
print(" | ".join(words))

# フォーマット
name, age = "Alice", 30
print(f"{name} is {age} years old.")
print("{} is {} years old.".format(name, age))
print("%-10s %d" % (name, age))

# スライス
t = "Python"
print(t[0:3])    # Pyt
print(t[::-1])   # nohtyP（逆順）

# 文字列チェック
print("123".isdigit())
print("abc".isalpha())
print("  ".isspace())
