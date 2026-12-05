import csv

copies = {}
errors = {}
with open("requests_ep08.csv",
          encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        name = row["name"]
        raw_count = row["copies"]
        if raw_count == "":
            copies[name] = None
        else:
            try:
                count = int(raw_count)
                if count < 0:
                    errors[name] = "負の部数：要確認"
                else:
                    copies[name] = count
            except ValueError:
                errors[name] = "数字として読めない"
print(copies)
print(errors)
