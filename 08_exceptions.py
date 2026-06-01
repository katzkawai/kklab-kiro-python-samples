# /// script
# requires-python = ">=3.11"
# ///
# 08_exceptions.py - 例外処理

# 基本的な try / except
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"エラー: {e}")

# 複数の例外
def parse_int(s):
    try:
        return int(s)
    except ValueError:
        print(f"'{s}' は整数に変換できません")
        return None
    except TypeError:
        print("型が不正です")
        return None

print(parse_int("42"))
print(parse_int("abc"))

# else / finally
try:
    x = int("100")
except ValueError:
    print("変換失敗")
else:
    print(f"変換成功: {x}")   # 例外がなければ実行
finally:
    print("常に実行される")   # 例外の有無に関わらず実行

# カスタム例外
class AgeError(ValueError):
    pass

def set_age(age):
    if age < 0 or age > 150:
        raise AgeError(f"不正な年齢: {age}")
    return age

try:
    set_age(-1)
except AgeError as e:
    print(f"カスタム例外: {e}")

# 例外の再送出
def risky():
    try:
        raise RuntimeError("内部エラー")
    except RuntimeError:
        print("ログ記録")
        raise  # 再送出

try:
    risky()
except RuntimeError as e:
    print(f"上位でキャッチ: {e}")
