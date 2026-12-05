copies = {"Emily": 2, "Lena": 0, "Valeria": None}
names = ["Emily", "Lena", "Valeria", "Sara"]
total = 0
for name in names:
    # 未登録・保留の部数は加えない
    if name in copies:
        if copies[name] is not None:
            total = total + copies[name]
            print(name, "→", total)
print("確定分の合計：", total, "部")
