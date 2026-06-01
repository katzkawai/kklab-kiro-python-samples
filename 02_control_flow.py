# /// script
# requires-python = ">=3.11"
# ///
# 02_control_flow.py - 条件分岐とループ

# if / elif / else
score = 75
if score >= 90:
    print("A")
elif score >= 70:
    print("B")
else:
    print("C")

# 三項演算子
label = "合格" if score >= 60 else "不合格"
print(label)

# for ループ
for i in range(5):
    print(i, end=" ")
print()

# リストのループ
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# enumerate
for i, fruit in enumerate(fruits):
    print(i, fruit)

# while ループ
n = 3
while n > 0:
    print(n)
    n -= 1

# break / continue
for i in range(10):
    if i == 3:
        continue  # スキップ
    if i == 6:
        break     # 終了
    print(i, end=" ")
print()
