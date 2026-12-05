import csv

copies = {}
with open("requests_ep08.csv",
          encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        name = row["name"]
        raw_count = row["copies"]
        if raw_count == "":
            copies[name] = None
        else:
            copies[name] = int(raw_count)
print(copies)
