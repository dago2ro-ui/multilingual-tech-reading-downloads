copies = {"Emily": 2, "Lena": 0, "Camille": 1, "Valeria": None}
# 一人分の案内文を返す処理をまとめる
def make_notice(name, copies):
    if name not in copies:
        return "未回答：回答をお願いする"
    elif copies[name] is None:
        return "保留：明日確認する"
    elif copies[name] == 0:
        return "追加印刷なし（0部）"
    else:
        return "印刷予定"
names = ["Emily", "Lena", "Camille", "Valeria", "Guest"]
for name in names:
    message = make_notice(name, copies)
    print(name, "→", message)
sample = {"Lena": 2}
print(make_notice("Lena", sample))
