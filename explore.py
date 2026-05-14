import csv

# Settings
MIN_DATE = "2026/01/01"

def is_la_county_zip(zip_code):
    # Make sure we have at least 5 characters to check
    if len(zip_code) < 5:
        return False

    # Grab just the first 5 characters in case there's a +4 extension
    zip_code = zip_code[:5]

    # Check the LA County ranges
    if "90001" <= zip_code <= "90899":
        return True
    if "91001" <= zip_code <= "91899":
        return True
    if "93500" <= zip_code <= "93599":
        return True

    return False

kept = 0

with open("Fictitious_Business_Name.csv", "r") as input_file:
    reader = csv.DictReader(input_file)

    with open("prospects.csv", "w", newline="") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=reader.fieldnames)
        writer.writeheader()

        for row in reader:
            if row["FilingType"] != "FBN Statement":
                continue

            if row["BusinessType"] not in ["Individual", "Married Couple"]:
                continue

            if row["FiledTS"] < MIN_DATE:
                continue

            if not is_la_county_zip(row["BusinessZipCode"]):
                continue

            writer.writerow(row)
            kept += 1

print(f"Done! Kept {kept} prospects. Saved to prospects.csv")