copies = {
    "Emily": 2,
    "Lena": 0,
    "Camille": 1,
    "Valeria": None
}
print("Camille:", "Camille" in copies)
print("希望部数:", copies.get("Camille", "未回答"))
print("Valeria:", "Valeria" in copies)
print("Lena:", "Lena" in copies)
print("Guest:", "Guest" in copies)
