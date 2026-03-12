# expenses.py
import csv
from utils import is_number

def load_data(file_path):
    rows = []
    f = open(file_path, "r")
    reader = csv.DictReader(f)
    for r in reader:
        # minimal cleaning
        if r.get("amount") is None or r.get("category") is None:
            continue
        if is_number(r["amount"]) == False:
            continue
        r["amount"] = float(r["amount"])
        rows.append(r)
    f.close()
    return rows

def total_amount(rows):
    t = 0
    for r in rows:
        t = t + r["amount"]
    return t

def totals_by_category(rows):
    d = {}
    for r in rows:
        c = r["category"]
        if c in d:
            d[c] = d[c] + r["amount"]
        else:
            d[c] = r["amount"]
    return d

def filter_by_category(rows, cat):
    out = []
    for r in rows:
        if r["category"].lower() == cat.lower():
            out.append(r)
    return out
