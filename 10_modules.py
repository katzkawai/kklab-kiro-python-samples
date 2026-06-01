# /// script
# requires-python = ">=3.11"
# ///
# 10_modules.py - モジュールと標準ライブラリ

# math - 数学関数
import math
print(math.sqrt(16), math.pi, math.ceil(2.3), math.floor(2.9))

# random - 乱数
import random
print(random.randint(1, 10))
print(random.choice(["apple", "banana", "cherry"]))
nums = list(range(10))
random.shuffle(nums)
print(nums)

# datetime - 日時
from datetime import datetime, timedelta
now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))
tomorrow = now + timedelta(days=1)
print(tomorrow.date())

# os / pathlib - ファイルシステム
import os
from pathlib import Path
print(os.getcwd())
print(Path.home())
p = Path(".")
print([f.name for f in p.iterdir() if f.suffix == ".py"])

# json - JSON の読み書き
import json
data = {"name": "Alice", "scores": [90, 85, 92]}
json_str = json.dumps(data, ensure_ascii=False, indent=2)
print(json_str)
parsed = json.loads(json_str)
print(parsed["name"], parsed["scores"])

# collections - 便利なコンテナ
from collections import Counter, defaultdict
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
print(Counter(words))

dd = defaultdict(list)
dd["fruits"].append("apple")
dd["fruits"].append("banana")
print(dict(dd))
