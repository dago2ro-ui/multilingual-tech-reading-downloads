copies = {"Emily": 2, "Lena": 0, "Camille": 1, "Valeria": None}
names = ["Emily", "Lena", "Camille", "Valeria", "Guest"]
# 未登録の人も確認するため、参加予定者のリストを使う
for name in names:
    if name not in copies:
        print(name, "→ 未回答：回答をお願いする")
    elif copies[name] is None:
        print(name, "→ 保留：明日確認する")
    elif copies[name] == 0:
        print(name, "→ 追加印刷なし")
    else:
        print(name, "→ 印刷予定")
for name in copies:
    print(name)
