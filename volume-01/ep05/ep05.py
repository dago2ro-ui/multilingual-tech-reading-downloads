copies = {"Emily": 2, "Lena": 0, "Camille": 1, "Valeria": None}
# 一人分の案内文を返す処理をまとめる
def make_notice(name, copies):
    if name not in copies:
        return "未回答：回答をお願いする"
    elif copies[name] is None:
        return "保留：明日確認する"
    elif copies[name] == 0:
        return "追加印刷なし"
    else:
        return "印刷予定"
print(make_notice("Valeria", copies))
print(make_notice("Lena", copies))
