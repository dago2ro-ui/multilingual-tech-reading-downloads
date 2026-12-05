import csv
with open("requests_10.csv",
          encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        print(row)
