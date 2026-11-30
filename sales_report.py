import csv

with open("sales.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    total = 0
    count = 0
    for row in reader:
        count = count + 1
        total = total + int(row["quantity"]) * float(row["price"])
 
    print(total)
    import json   # ضعها في أول الملف مع import csv

    summary = {"total_sales": total, "orders": count}

    with open("summary.json", "w", encoding="utf-8") as out:
        json.dump(summary, out, indent=2)