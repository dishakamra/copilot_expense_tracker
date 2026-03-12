# app.py
from expenses import load_data, total_amount, totals_by_category, filter_by_category

def main():
    fp = "sample_expenses.csv"
    rows = load_data(fp)

    print("1. Show total")
    print("2. Show totals by category")
    print("3. Filter by category")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        print("TOTAL:", total_amount(rows))
    elif choice == "2":
        d = totals_by_category(rows)
        for k in d:
            print(k, ":", d[k])
    elif choice == "3":
        c = input("Enter category: ")
        f = filter_by_category(rows, c)
        for r in f:
            print(r["date"], r["category"], r["amount"], r["note"])
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()
