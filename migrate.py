import sqlite3

# Open the existing database
connection = sqlite3.connect("prospects.db")
cursor = connection.cursor()

# Try to add the new column. Default value is 0 (alive).
try:
    cursor.execute("ALTER TABLE prospects ADD COLUMN is_dead INTEGER DEFAULT 0")
    print("Added is_dead column successfully.")
except sqlite3.OperationalError as error:
    print(f"Column may already exist: {error}")

# Save changes and close
connection.commit()
connection.close()