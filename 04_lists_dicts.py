# /// script
# requires-python = ">=3.11"
# ///
# 04_lists_dicts.py - リストと辞書

# --- リスト ---
nums = [3, 1, 4, 1, 5, 9, 2, 6]

print(nums[0], nums[-1])       # 先頭・末尾
print(nums[1:4])               # スライス
print(sorted(nums))            # ソート（元は変わらない）

nums.append(7)
nums.remove(1)                 # 最初の 1 を削除
print(nums)

# よく使うメソッド
print(len(nums), sum(nums), min(nums), max(nums))

# --- タプル（変更不可のリスト）---
point = (10, 20)
x, y = point
print(x, y)

# --- 辞書 ---
person = {"name": "Alice", "age": 25, "city": "Tokyo"}

print(person["name"])
print(person.get("email", "N/A"))  # キーがなければデフォルト値

person["age"] = 26
person["email"] = "alice@example.com"

for key, value in person.items():
    print(f"  {key}: {value}")

print(list(person.keys()))
print(list(person.values()))

# --- セット ---
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a & b)  # 積集合
print(a | b)  # 和集合
print(a - b)  # 差集合
