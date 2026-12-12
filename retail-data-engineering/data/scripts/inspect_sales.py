import csv

with open("sales.csv", "r")as f:
    d = csv.DictReader(f)

    x = []
    y = []
    revenue = []
    for line in d:
        print(int(line["quantity"]),int(line["price"]))
        revenue = int(line["quantity"]) * int(line["price"])
        y += int(line["price"])
        print(line["order_id"], line["price"])