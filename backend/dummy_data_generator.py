import csv
import random
from datetime import datetime, timedelta

# ---------------------------------------------
# Step 1: Create custodian.csv
# ---------------------------------------------

def generate_custodian_data(num_rows=100):
    isins = [
        "US0378331005",  # Apple
        "US02079K3059",  # Alphabet
        "US6549022043",  # Nike
        "US9843321043",  # Yelp
        "US5949181045"   # Microsoft
    ]

    base_date = datetime(2024, 1, 1)
    custodian_rows = []

    for trade_id in range(1, num_rows + 1):
        row = {
            "trade_id": trade_id,
            "date": (base_date + timedelta(days=trade_id % 15)).strftime("%Y-%m-%d"),
            "isin": random.choice(isins),
            "qty": random.randint(1, 50),
            "amount": random.randint(500, 20000)
        }
        custodian_rows.append(row)

    return custodian_rows


# ---------------------------------------------
# Step 2: Duplicate → internal_book.csv
# ---------------------------------------------

def duplicate_internal_book(custodian_rows):
    return [row.copy() for row in custodian_rows]


# ---------------------------------------------
# Step 3: Change some amounts (introduce mismatches)
# ---------------------------------------------

def introduce_amount_mismatches(rows, percentage=0.10):
    num_mismatches = int(len(rows) * percentage)
    mismatched_indexes = random.sample(range(len(rows)), num_mismatches)

    for idx in mismatched_indexes:
        original_amount = rows[idx]["amount"]
        rows[idx]["amount"] = original_amount + random.randint(-300, 300)

    print(f"Amount mismatches introduced: {num_mismatches}")


# ---------------------------------------------
# Step 4: Delete some rows (missing records)
# ---------------------------------------------

def delete_some_rows(rows, percentage=0.05):
    num_to_delete = int(len(rows) * percentage)
    indexes_to_delete = sorted(random.sample(range(len(rows)), num_to_delete), reverse=True)

    for idx in indexes_to_delete:
        del rows[idx]

    print(f"Internal book rows deleted: {num_to_delete}")


# ---------------------------------------------
# Step 5: Add extra rows (extra trades not in custodian)
# ---------------------------------------------

def add_extra_rows(rows, num_extra=5):
    next_trade_id = max(r["trade_id"] for r in rows) + 1

    for i in range(num_extra):
        rows.append({
            "trade_id": next_trade_id + i,
            "date": "2024-01-10",
            "isin": "US9999999999",
            "qty": random.randint(1, 50),
            "amount": random.randint(500, 20000)
        })

    print(f"Extra rows added: {num_extra}")


# ---------------------------------------------
# Save CSV helper
# ---------------------------------------------
# Mismatches:
# Issue Type	How Many
# Amount mismatches	~10% of rows
# Deleted rows	~5% missing trades
# Extra rows	5 new fake rows

def save_csv(filename, rows):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["trade_id", "date", "isin", "qty", "amount"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"{filename} saved ({len(rows)} rows)")


# ---------------------------------------------
# MAIN SCRIPT
# ---------------------------------------------

def main():
    # Step 1
    custodian_rows = generate_custodian_data()
    save_csv("custodian.csv", custodian_rows)

    # Step 2
    internal_rows = duplicate_internal_book(custodian_rows)

    # Step 3
    introduce_amount_mismatches(internal_rows, percentage=0.10)

    # Step 4
    delete_some_rows(internal_rows, percentage=0.05)

    # Step 5
    add_extra_rows(internal_rows, num_extra=5)

    # Save final internal_book.csv
    save_csv("internal_book.csv", internal_rows)

    print("\nData generation complete! Run your reconciliation engine next.\n")


if __name__ == "__main__":
    main()
