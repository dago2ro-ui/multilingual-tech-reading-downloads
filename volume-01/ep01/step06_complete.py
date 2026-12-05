copies = {
    "Emily": 2,
    "Lena": 0
}

copies["Camille"] = 1

print("Camille:", copies.get("Camille", "未回答"))
print("Lena:", copies.get("Lena", "未回答"))
