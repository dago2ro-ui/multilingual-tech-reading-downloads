raw_count = "two"
try:
    count = int(raw_count)
    print("変換結果:", count)
except ValueError:
    print("変換できません")
print("確認終了")
