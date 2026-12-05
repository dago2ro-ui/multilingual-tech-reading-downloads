copies = {"Emily": 2, "Lena": 0, "Camille": 1, "Valeria": None}
name = "Valeria"
# 未登録の名前は先に判定し、値を直接参照しない
if name not in copies:
    print("未回答：回答をお願いする")
elif copies[name] is None:
    print("保留：明日確認する")
elif copies[name] == 0:
    print("追加印刷なし")
else:
    print("印刷予定")
