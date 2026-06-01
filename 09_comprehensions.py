# /// script
# requires-python = ">=3.11"
# ///
# 09_comprehensions.py - 内包表記

# リスト内包表記
squares = [x**2 for x in range(10)]
print(squares)

# 条件付き
evens = [x for x in range(20) if x % 2 == 0]
print(evens)

# ネスト
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
for row in matrix:
    print(row)

# 辞書内包表記
word_len = {word: len(word) for word in ["apple", "banana", "cherry"]}
print(word_len)

# セット内包表記
unique_mods = {x % 5 for x in range(20)}
print(unique_mods)

# ジェネレータ式（メモリ効率が良い）
gen = (x**2 for x in range(10))
print(next(gen))  # 0
print(next(gen))  # 1
print(sum(gen))   # 残りの合計 (4+9+...+81)

# map / filter との比較
nums = [1, 2, 3, 4, 5, 6]
# filter + map の代わりに内包表記
result = [x * 2 for x in nums if x % 2 == 0]
print(result)  # [4, 8, 12]
