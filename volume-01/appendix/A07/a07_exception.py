try:
    with open("requests.csv",
              encoding="utf-8-sig", newline="") as f:
        print(f.closed)
        int("two")
except ValueError:
    print("変換できません")
print(f.closed)
