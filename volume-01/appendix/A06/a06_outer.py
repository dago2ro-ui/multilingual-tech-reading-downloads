raw_values = ["2", "two", "0"]
# 例外が起きると繰り返し全体を抜ける
try:
    for raw_count in raw_values:
        print(raw_count, "→", int(raw_count))
except ValueError:
    print("変換できません")
print("確認終了")
