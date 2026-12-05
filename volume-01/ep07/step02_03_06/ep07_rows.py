import csv
with open("requests.csv",
          encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        print(row)
