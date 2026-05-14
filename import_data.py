import csv
import sqlite3

# Connect to the database (creates the file if it doesn't exist)
connection = sqlite3.connect("prospects.db")
cursor = connection.cursor()

# Delete the table if it already exists, so we can re-run this script fresh
cursor.execute("DROP TABLE IF EXISTS prospects")

# Create a new table with the columns we need
cursor.execute("""
    CREATE TABLE prospects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        business_name TEXT,
        owner_name TEXT,
        address TEXT,
        city TEXT,
        zip_code TEXT,
        filed_date TEXT,
        status TEXT DEFAULT 'New',
        notes TEXT DEFAULT '',
        phone TEXT DEFAULT '',
        website TEXT DEFAULT ''
    )
""")

# Read the prospects.csv file and insert each row into the database
count = 0
with open("prospects.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute("""
            INSERT INTO prospects (business_name, owner_name, address, city, zip_code, filed_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            row["BusinessName"],
            row["RegisteredOwnerName"],
            row["BusinessAddress"],
            row["BusinessCity"],
            row["BusinessZipCode"],
            row["FiledTS"]
        ))
        count += 1

# Save and close
connection.commit()
connection.close()

print(f"Done! Imported {count} prospects into prospects.db")