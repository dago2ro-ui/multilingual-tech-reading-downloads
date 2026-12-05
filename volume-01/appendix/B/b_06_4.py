raw_values = ["3", "-1", "0", "two"]
# 一人分の変換に失敗しても次の入力を確認する
for raw_count in raw_values:
    try:
        count = int(raw_count)
        if count < 0:
            print(raw_count, "→ 負の部数：要確認")
        else:
            print(raw_count, "→ 数字として確認:", count)
    except ValueError:
        print(raw_count, "→ 数字として読めない")
