import pandas as pd
from pathlib import Path

file_path = Path("data/sample_inventory.xlsx")

print("WORKFLOW AUTOMATION EVALUATION")
print("--------------------------------")

if not file_path.exists():

    print("FAIL: Sample spreadsheet not found.")
    print("Run: python create_sample_data.py")

else:

    df = pd.read_excel(file_path)

    print("PASS: Spreadsheet loaded successfully.")

    required = [
        "Order_ID",
        "Product",
        "Quantity",
        "Unit_Price",
        "Status"
    ]

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:

        print("FAIL: Missing columns:", missing)

    else:

        print("PASS: Required columns exist.")

        exceptions = 0

        exceptions += int(
            df["Order_ID"].duplicated(keep=False).sum()
        )

        exceptions += int(
            df[required].isna().sum().sum()
        )

        quantity = pd.to_numeric(
            df["Quantity"],
            errors="coerce"
        )

        price = pd.to_numeric(
            df["Unit_Price"],
            errors="coerce"
        )

        exceptions += int(
            (quantity < 0).sum()
        )

        exceptions += int(
            (price < 0).sum()
        )

        exceptions += int(
            (~df["Status"].isin(
                ["Completed", "Pending", "Cancelled"]
            ) & df["Status"].notna()).sum()
        )

        print("Total records:", len(df))
        print("Detected exceptions:", exceptions)

        if exceptions > 0:
            print("PASS: Exceptions detected successfully.")
        else:
            print("WARNING: No exceptions found.")

print("\nEvaluation completed!")