copies = {"Emily": 2, "Lena": 0, "Camille": 1, "Valeria": None}
print("登録あり:", "Valeria" in copies)
print("登録値:", copies.get("Valeria", "未回答"))
print("未登録:", "Guest" not in copies)
