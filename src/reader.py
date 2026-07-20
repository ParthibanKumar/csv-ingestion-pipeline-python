"""Read CSV files from the source directory."""
import os
import csv
from config import SOURCE_DIR

# Below is a walkthrough of how DictReader works
# with open("data/raw/sales_jan.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         print(row)
#         print(row["region"])

# Below is walkthrough of the how manual dictionary function works which is alternate for the DictReader function.
#     reader = csv.reader(f)
#     header = next(reader)
#     for row in reader:
#         print(row)
#         record = dict(zip(header, row))
#         print(record["region"])


"""Main Code Functinality Start here"""

def read_csv_files(source_dir):
 """Read all CSVs in a folder, yielding each row with its source file and line number."""
 for file in source_dir.glob("*.csv"):
        with open(file) as f:
            reader = csv.DictReader(f)
            for line_number, row in enumerate(reader, start=2):
                yield row, file.name, line_number

# def read_csv_files(source_dir):
 """Read all CSVs in a folder, returning all row with its source file and line number."""
#     rows = []
#     for file in source_dir.glob("*.csv"):
#         with open(file) as f:
#             reader = csv.DictReader(f)
#             for line_number, row in enumerate(reader, start=2):
#                 rows.append((row, file.name, line_number))
#     return rows

"""Below is gaurd where it returns the entire result from the called function."""

if __name__ == "__main__":
    print(f"This is the place where code is now running from: {os.getcwd()}")
    for row, filename, line_no in read_csv_files(SOURCE_DIR):
        print(filename, line_no, row)

"""Below is just a work around of the how DictReader function works. You might get a result like below:"""
# sales_feb.csv 2 {'order_id': '12', 'region': 'York', 'amount': '410.00', 'order_date': '2026-02-01'}
# sales_feb.csv 3 {'order_id': '13', 'region': 'Manchester', 'amount': '95.50', 'order_date': '2026-02-02'}
# sales_feb.csv 4 {'order_id': '14', 'region': 'London', 'amount': '0', 'order_date': '2026-02-03'}
# sales_feb.csv 5 {'order_id': '15', 'region': 'Leeds', 'amount': '', 'order_date': '2026-02-04'}
# sales_feb.csv 6 {'order_id': '16', 'region': 'London', 'amount': '175.75', 'order_date': '2026-02-05'}
# sales_feb.csv 7 {'order_id': '1', 'region': 'London', 'amount': '250.50', 'order_date': '2026-01-15'}
# sales_jan.csv 2 {'order_id': '1', 'region': 'London', 'amount': '250.50', 'order_date': '2026-01-15'}
# sales_jan.csv 3 {'order_id': '2', 'region': 'Leeds', 'amount': '90.00', 'order_date': '2026-01-16'}
# sales_jan.csv 4 {'order_id': '3', 'region': 'York', 'amount': '', 'order_date': '2026-01-17'}
# sales_jan.csv 5 {'order_id': '4', 'region': 'Paris', 'amount': '120.00', 'order_date': '2026-01-18'}
# sales_jan.csv 6 {'order_id': 'abc', 'region': 'London', 'amount': '75.00', 'order_date': '2026-01-19'}
# sales_jan.csv 7 {'order_id': '6', 'region': '  Leeds  ', 'amount': '-50.00', 'order_date': '2026-01-20'}
# sales_jan.csv 8 {'order_id': '7', 'region': 'London', 'amount': '300.00', 'order_date': '2026-01-21'}
# sales_jan.csv 9 {'order_id': '8', 'region': 'York', 'amount': '180.25', 'order_date': '2026-13-45'}
# sales_jan.csv 10 {'order_id': '9', 'region': '', 'amount': '145.00', 'order_date': '2026-01-23'}
# sales_jan.csv 11 {'order_id': '10', 'region': 'London', 'amount': 'abc', 'order_date': '2026-01-24'}
# sales_jan.csv 12 {'order_id': '11', 'region': 'Leeds', 'amount': '220.00', 'order_date': '2026-01-25'}