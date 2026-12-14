from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "customers.csv")
    cleaned = []
    for r in raw:
        tenure = max(0, int(r["tenure_months"]))
        contract = r["contract_type"].strip().title()
        charge = max(10.0, float(r["monthly_charge"]))
        tickets = max(0, int(r["support_tickets"]))
        pay = r["payment_method"].strip().title()
        churn = r["churn"].strip()

        cleaned.append({
            "customer_id": r["customer_id"].strip(),
            "name": r["name"].strip(),
            "tenure_months": str(tenure),
            "contract_type": contract,
            "monthly_charge": f"{charge:.1f}",
            "support_tickets": str(tickets),
            "payment_method": pay,
            "churn": churn
        })
    write_csv(BASE / "data" / "processed" / "customers_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/customers_clean.csv")

if __name__ == "__main__":
    clean_data()
