from pathlib import Path
import pandas as pd

input_folder = Path("Input")
output_folder = Path("Output")

output_folder.mkdir(exist_ok=True)

csv_files = list(input_folder.glob("*.csv"))

for file in csv_files:

    if not csv_files:

        print("Csv does not exist")
    else:

        df = pd.read_csv(file)

        orginal_rows = len(df)

        print(f"Checking missing values: {file.name}")
        print(df.isnull().sum())

        df = df.dropna()
        df = df.drop_duplicates()

        df["City"] = df["City"].str.title()
        df["Name"] = df["Name"].str.strip()
        df["Email"] = df["Email"].str.strip()

        output_file = f"cleaned_{file.stem}.csv"
        df.to_csv(f"Output/{output_file}",index=False)

        cleaned_rows = len(df)

print("Output file created successfully.")

removed_rows = orginal_rows - cleaned_rows
print("Removed Rows: ",removed_rows)




