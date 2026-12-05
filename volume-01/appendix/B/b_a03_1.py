copies = {"Lena": 0}
name = "Lena"
if name in copies:
    print("登録済み")
elif copies[name] == 0:
    print("追加印刷なし")
