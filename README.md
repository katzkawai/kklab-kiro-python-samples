# kklab-kiro-python-samples

Python の基本文法を学ぶためのサンプルスクリプト集です。

## ファイル一覧

| ファイル | 内容 |
|---|---|
| `01_variables.py` | 変数とデータ型 |
| `02_control_flow.py` | 条件分岐とループ |
| `03_functions.py` | 関数 |
| `04_lists_dicts.py` | リストと辞書 |
| `05_string_ops.py` | 文字列操作 |
| `06_file_io.py` | ファイル入出力 |
| `07_classes.py` | クラスとオブジェクト指向 |
| `08_exceptions.py` | 例外処理 |
| `09_comprehensions.py` | 内包表記 |
| `10_modules.py` | モジュールと標準ライブラリ |

## 実行方法

各スクリプトは [PEP 723](https://peps.python.org/pep-0723/) のインラインメタデータに準拠しています。

### uv（推奨）

[uv](https://docs.astral.sh/uv/) を使うと、Python のインストールなしに直接実行できます。

```bash
uv run 01_variables.py
uv run 02_control_flow.py
# ... 以降も同様
```

全スクリプトをまとめて実行する場合:

```bash
for f in *.py; do echo "=== $f ==="; uv run "$f"; done
```

### python

Python 3.11 以上が必要です。

```bash
python 01_variables.py
python 02_control_flow.py
# ... 以降も同様
```

全スクリプトをまとめて実行する場合:

```bash
for f in *.py; do echo "=== $f ==="; python "$f"; done
```

## 更新履歴

### 2026-06-02
- 初回リリース（`01_variables.py` ～ `10_modules.py`）
