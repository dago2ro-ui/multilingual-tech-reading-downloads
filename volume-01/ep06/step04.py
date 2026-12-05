raw_count = "two"
try:
    count = int(raw_count)
    print("希望部数:", count)
except ValueError:
    print("数字として読み取れません")
print("確認を続けます")
