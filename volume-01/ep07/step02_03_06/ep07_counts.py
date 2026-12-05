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
            count = int(raw_count)
            print(name, "→", count)
