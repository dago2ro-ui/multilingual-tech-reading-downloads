names = ["Emily", "Lena", "Emily", "Camille"]
seen = {}
for name in names:
    if name in seen:
        print(name, "→ 重複：要確認")
    else:
        seen[name] = True
