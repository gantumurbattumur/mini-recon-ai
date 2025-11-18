import pandas as pd

def run_reconciliation():
    custodian = pd.read_csv("data/custodian.csv")
    internal = pd.read_csv("data/internal_book.csv")

    issues = []

    cust_ids = set(custodian["trade_id"])
    int_ids = set(internal["trade_id"])

    # Amount mismatches
    merged = custodian.merge(internal, on="trade_id", how="inner", suffixes=("_cust", "_int"))
    for _, row in merged.iterrows():
        if row["amount_cust"] != row["amount_int"]:
            issues.append({
                "trade_id": int(row["trade_id"]),
                "type": "AmountMismatch",
                "details": f"Custodian={row['amount_cust']}, Internal={row['amount_int']}",
                "ai_cause": None,
                "ai_action": None,
                "status": "open"
            })

    # Missing in internal
    for tid in sorted(cust_ids - int_ids):
        issues.append({
            "trade_id": tid,
            "type": "MissingInInternalBook",
            "details": "Exists in custodian but missing in internal book.",
            "ai_cause": None,
            "ai_action": None,
            "status": "open"
        })

    # Missing in custodian
    for tid in sorted(int_ids - cust_ids):
        issues.append({
            "trade_id": tid,
            "type": "MissingInCustodian",
            "details": "Exists in internal book but missing in custodian.",
            "ai_cause": None,
            "ai_action": None,
            "status": "open"
        })

    return issues
