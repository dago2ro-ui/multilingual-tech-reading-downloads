raw_values = ["2", "two", "0"]
# 一人分の変換に失敗しても次の入力を確認する
for raw_count in raw_values:
    try:
        print(raw_count, "→", int(raw_count))
    except ValueError:
        print(raw_count, "→ 変換できません")
print("確認終了")
