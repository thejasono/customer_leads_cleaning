import pandas as pd
import re

def clean_email(email):
    """Fix common email issues and validate format."""
    if pd.isna(email):
        return None
    email = str(email).lower().replace("(at)", "@").replace("@@", "@")
    if not email.endswith(".com"):
        email += ".com"
    # Basic validation
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return email if re.match(pattern, email) else None

def clean_phone(phone):
    """Normalize phone numbers to digits only, keep last 10-12 digits."""
    if pd.isna(phone) or phone.strip() == "":
        return None
    digits = re.sub(r"\D", "", phone)  # remove non-digits
    if len(digits) >= 10:
        return digits[-10:]  # take last 10 (US-style)
    return None

def clean_location(loc):
    """Capitalize city names and trim extra text like , USA."""
    if pd.isna(loc):
        return None
    loc = str(loc).strip().lower()
    loc = loc.replace(", usa", "")
    return loc.title()

def clean_dataset(input_file, output_file):
    df = pd.read_csv(input_file)

    # Apply cleaning functions
    df["Email"] = df["Email"].apply(clean_email)
    df["Phone"] = df["Phone"].apply(clean_phone)
    df["Location"] = df["Location"].apply(clean_location)
    df["Name"] = df["Name"].str.title().str.strip()

    # Drop duplicates (based on email or phone)
    df = df.drop_duplicates(subset=["Email", "Phone"], keep="first")

    # Drop rows with no valid contact info
    df = df.dropna(subset=["Email", "Phone"], how="all")

    df.to_csv(output_file, index=False)
    print(f"Clean dataset saved to {output_file} with {len(df)} rows.")

if __name__ == "__main__":
    clean_dataset("raw_leads.csv", "clean_leads.csv")
