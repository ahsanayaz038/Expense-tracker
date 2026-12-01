"""
Expense Tracker - Project 2
Task: Record your expenses, view them, and calculate totals by category.

Data is saved in the expenses.csv file.

Run: python expense_tracker.py

"""

import csv
from datetime import date
from pathlib import Path

FILE_NAME = "expenses.csv"


def add_expense():
    """Naya kharcha add karta hai."""
    print("\n--- Naya Kharcha ---")
    item = input("Kya khareeda? (misal: Chai): ").strip()
    try:
        amount = float(input("Kitne rupees? (misal: 150): ").strip())
    except ValueError:
        print("Ghalat amount! Sirf number likho, jaise 150")
        return

    category = input("Category? (Khana / Travel / Study / Other): ").strip() or "Other"
    today = date.today().isoformat()

    file_exists = Path(FILE_NAME).exists()
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["date", "item", "category", "amount"])
        writer.writerow([today, item, category, amount])

    print(f"Save ho gaya: {item} - Rs {amount} ({category})")


def show_expenses():
    """Saare kharchay dikhata hai."""
    if not Path(FILE_NAME).exists():
        print("\nAbhi koi kharcha nahi hai. Pehle add karo.")
        return

    print("\n--- Saare Kharchay ---")
    total = 0
    with open(FILE_NAME, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"{row['date']} | {row['item']} | {row['category']} | Rs {row['amount']}")
            total += float(row["amount"])
    print(f"\nTotal kharcha: Rs {total}")


def summary_by_category():
    """Har category ka total dikhata hai."""
    if not Path(FILE_NAME).exists():
        print("\nAbhi koi kharcha nahi hai. Pehle add karo.")
        return

    totals = {}
    with open(FILE_NAME, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cat = row["category"]
            totals[cat] = totals.get(cat, 0) + float(row["amount"])

    print("\n--- Category ke hisab se Total ---")
    for cat, amount in totals.items():
        print(f"{cat}: Rs {amount}")


def main():
    print("=== Expense Tracker ===")
    while True:
        print("\n1. Kharcha add karo")
        print("2. Saare kharchay dekho")
        print("3. Category ka total dekho")
        print("4. Band karo")
        choice = input("Apni pasand likho (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            summary_by_category()
        elif choice == "4":
            print("Allah Hafiz! Kharcha save hai.")
            break
        else:
            print("Ghalat pasand! 1, 2, 3 ya 4 likho.")


if __name__ == "__main__":
    main()
