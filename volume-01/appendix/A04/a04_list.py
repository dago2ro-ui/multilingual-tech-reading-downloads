copies = {"Emily": 2, "Lena": 0, "Camille": 1, "Valeria": None}
names = ["Emily", "Lena", "Camille", "Valeria", "Guest"]
# 未登録の人も確認するため、参加予定者のリストを使う
for name in names:
    if name in copies:
        print(name, "登録済み")
    else:
        print(name, "未登録")
