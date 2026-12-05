import csv

# ① 一人分の案内文を作る関数（第5話を再利用）
def make_notice(name, copies):
    if name not in copies:
        return "未回答：回答をお願いする"
    elif copies[name] is None:
        return "保留：明日確認する"
    elif copies[name] == 0:
        return "追加印刷なし（0部）"
    else:
        return "印刷予定"

# ② CSVの読み込み・入力確認（第6・7話を応用）
# ③ 正常・保留と入力不備を別の辞書に整理（第8話）
copies = {}
errors = {}
with open("requests_ep08.csv",
          encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        name = row["name"]
        raw_count = row["copies"]
        if raw_count == "":
            copies[name] = None
        else:
            try:
                count = int(raw_count)
                if count < 0:
                    errors[name] = "負の部数：要確認"
                else:
                    copies[name] = count
            except ValueError:
                errors[name] = "数字として読めない"

# ④ 参加予定者を基準に未回答も確認（第4・5話を応用）
names = ["Emily", "Lena", "Camille", "Valeria",
         "Alex", "Mika", "Noah", "Sara"]
total = 0
for name in names:
    if name in errors:
        message = errors[name]
    else:
        message = make_notice(name, copies)
        # ⑤ 確定した部数だけを集計（第8話）
        if name in copies:
            if copies[name] is not None:
                total = total + copies[name]
    print(name, "→", message)
print("確定分の合計：", total, "部")
