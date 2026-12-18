from pathlib import Path

import pandas as pd

CSV_FOLDER = Path("data/raw/movies_csv")

csv_files = sorted(CSV_FOLDER.glob("*.csv"))
print("CSV files found:", len(csv_files))

for csv_path in csv_files:
    table = pd.read_csv(csv_path)

    # 40 "=" signs in a row: just a divider line so each file's report is easy to spot
    print("=" * 40)
    print("File:", csv_path.name)
    print("Rows and columns:", table.shape)

    print("Column types:")
    print(table.dtypes)

    print("Missing values per column:")
    print(table.isna().sum())

    print("Duplicate rows:", table.duplicated().sum())

