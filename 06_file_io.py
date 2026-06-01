# /// script
# requires-python = ">=3.11"
# ///
# 06_file_io.py - ファイル入出力

# ファイルへの書き込み
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("1行目\n")
    f.write("2行目\n")
    f.writelines(["3行目\n", "4行目\n"])

# ファイルの読み込み（全体）
with open("sample.txt", encoding="utf-8") as f:
    content = f.read()
print(content)

# 1行ずつ読み込み
with open("sample.txt", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())

# 追記モード
with open("sample.txt", "a", encoding="utf-8") as f:
    f.write("5行目（追記）\n")

# 行リストとして読み込み
with open("sample.txt", encoding="utf-8") as f:
    lines = f.readlines()
print(f"合計 {len(lines)} 行")

# クリーンアップ
import os
os.remove("sample.txt")
print("sample.txt を削除しました")
