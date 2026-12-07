from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "customers.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} customer subscription records.")
    churned = sum(1 for r in rows if r["churn"] == "1")
    print(f"Historical Churn Rate: {churned} / {len(rows)} ({churned/len(rows)*100:.1f}%)")
    contracts = {r["contract_type"] for r in rows}
    print(f"Contract Types: {', '.join(sorted(contracts))}")

if __name__ == '__main__':
    main()
