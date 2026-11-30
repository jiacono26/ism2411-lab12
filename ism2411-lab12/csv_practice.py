# Reflection
#
# 1. You've now completed a full ETL pipeline: read a CSV, transform
# the data, write a new CSV. How does this compare to doing the same
# task in Excel? What can Python do that Excel can't do easily, and
# vice versa?
# In Excel this same job would mean opening the file, adding a total
# column with formulas, filtering it, and saving a copy by hand, which
# is fine once but slow and error-prone to repeat. Python can rerun the
# whole pipeline on a new file in seconds, handle far more rows than a
# spreadsheet comfortably can, and produce the same outputs the same
# way every time. Excel is still easier for quickly looking at the
# data, making a one-off chart, or fixing a single cell by eye.
#
# 2. Exercise 8 showed you append mode. Think of a real business
# process that would benefit from an append-mode log file - describe
# it and explain why append mode is the right tool.
# A daily sales or inventory process would benefit from an append-mode
# log: every time the script runs it adds one timestamped line with the
# total it processed, building an audit trail over days and weeks.
# Append mode is the right tool because it preserves every earlier
# entry instead of overwriting them, so problems can be traced back to
# when they started. Writing with "w" mode would erase that history on
# every run.

import csv
from datetime import datetime

# --- Exercise 1: Setup ---
# sales.csv sits at data/sales.csv, next to this script, with the header
# row: product, price, quantity and 12 data rows. Every exercise below
# opens it at that relative path, which works when the script is run
# from this folder.

# --- Exercise 2: Read and print raw rows ---
with open("data/sales.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# --- Exercise 3: Skip the header ---
with open("data/sales.csv", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print(header)
    for row in reader:
        print(row)

# --- Exercise 4: Compute totals ---
total_revenue = 0
with open("data/sales.csv", newline="") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])
        line_total = price * quantity
        total_revenue += line_total
        print(f"{product}: {quantity} units × ${price:.2f} = ${line_total:.2f}")
print(f"Total revenue: ${total_revenue:.2f}")

# --- Exercise 5: Filter and write ---
original_count = 0
written_count = 0
with open("data/sales.csv", newline="") as infile, \
        open("data/cleaned.csv", "w", newline="") as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    next(reader)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for row in reader:
        original_count += 1
        price = float(row[1])
        quantity = int(row[2])
        line_total = price * quantity
        if line_total > 100:
            writer.writerow([row[0], row[1], row[2], f"{line_total:.2f}"])
            written_count += 1
print(f"Rows written to cleaned.csv: {written_count} of {original_count} original rows")

# --- Exercise 6: csv.DictReader ---
# csv.reader is simpler when the column order is fixed and you just need
# rows by position. DictReader is clearer when you want fields by name,
# and it keeps working if the columns are reordered in the file.
dict_total = 0
with open("data/sales.csv", newline="") as file:
    dict_reader = csv.DictReader(file)
    for row in dict_reader:
        dict_total += float(row["price"]) * int(row["quantity"])
print(f"Total revenue (DictReader): ${dict_total:.2f}")

# --- Exercise 7: Sales summary by product ---
summary = {}
with open("data/sales.csv", newline="") as file:
    dict_reader = csv.DictReader(file)
    for row in dict_reader:
        product = row["product"]
        line_total = float(row["price"]) * int(row["quantity"])
        summary[product] = summary.get(product, 0) + line_total
for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")

# --- Exercise 8: Append mode log ---
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open("data/run_log.txt", "a") as log:
    log.write(f"{timestamp} - Total revenue: ${total_revenue:.2f}\n")
print(f"Logged run at {timestamp}")
