import pandas as pd
from pathlib import Path

data = [
    [101, "Laptop", 5, 45000, "Completed"],
    [102, "Mouse", 20, 500, "Completed"],
    [103, "Keyboard", 10, 1200, "Pending"],
    [104, "Monitor", 3, 12000, "Completed"],
    [105, "Printer", 2, 8500, "Pending"],
    [106, "Laptop", -2, 45000, "Completed"],
    [107, "Mouse", 15, 500, "Completed"],
    [108, "Keyboard", 8, 1200, "Pending"],
    [109, "Monitor", 4, 12000, "Completed"],
    [110, "Printer", 1, 8500, "Pending"],
    [111, "Laptop", 7, 45000, "Completed"],
    [112, "Mouse", None, 500, "Pending"],
    [113, "Keyboard", 12, 1200, "Completed"],
    [114, "Monitor", 2, 12000, "Completed"],
    [115, "Printer", 3, 8500, "Pending"],
    [116, "Laptop", 4, -45000, "Completed"],
    [117, "Mouse", 25, 500, "Completed"],
    [118, "Keyboard", 6, 1200, "Pending"],
    [119, "Monitor", 3, 12000, "Unknown"],
    [120, "Printer", 2, 8500, "Completed"]
]

columns = [
    "Order_ID",
    "Product",
    "Quantity",
    "Unit_Price",
    "Status"
]

df = pd.DataFrame(data, columns=columns)

Path("data").mkdir(exist_ok=True)

df.to_excel(
    "data/sample_inventory.xlsx",
    index=False
)

print("Sample spreadsheet created successfully!")
print("Total records:", len(df))