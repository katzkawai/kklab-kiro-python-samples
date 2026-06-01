# /// script
# requires-python = ">=3.11"
# ///
# 03_functions.py - 関数

# 基本的な関数
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))

# デフォルト引数
def power(base, exp=2):
    return base ** exp

print(power(3))     # 9
print(power(2, 10)) # 1024

# キーワード引数
def profile(name, age, city="Tokyo"):
    print(f"{name}, {age}歳, {city}")

profile("Bob", 25)
profile("Carol", 30, city="Osaka")

# 可変長引数
def total(*args):
    return sum(args)

print(total(1, 2, 3, 4))  # 10

# キーワード可変長引数
def show_info(**kwargs):
    for k, v in kwargs.items():
        print(f"  {k}: {v}")

show_info(name="Dave", lang="Python")

# lambda
square = lambda x: x * x
print(square(5))  # 25

# 関数を返す関数（クロージャ）
def multiplier(n):
    return lambda x: x * n

double = multiplier(2)
print(double(7))  # 14
