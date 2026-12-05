import csv
with open("requests.csv",
          encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        name = row["name"]
        raw_count = row["copies"]
        # 空欄は保留なので、整数への変換より先に分ける
        if raw_count == "":
            print(name, "→ 保留")
        else:
            # 変換に失敗しても、次の行の確認を続ける
            try:
                count = int(raw_count)
                if count < 0:
                    print(name, "→ 負の部数：要確認")
                else:
                    print(name, "→", count)
            except ValueError:
                print(name, "→ 数字として読めない")
