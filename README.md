
# Customer Leads Cleaning Pipeline

## Overview

This project demonstrates a **data cleaning workflow** for messy customer lead datasets, modeled after a real e-commerce use case.

The raw dataset (`raw_leads.csv`) contains **1,000 synthetic customer leads** with deliberately introduced issues that mirror real-world problems:

* Inconsistent name capitalization
* Invalid or duplicate emails (`(at)` instead of `@`, `@@`, missing `.com`)
* Messy or missing phone numbers (different formats, empty fields)
* Inconsistent location formatting (abbreviations, lowercase, trailing “, USA”)

> ⚠️ Note: The dataset is synthetic and does not contain any real personal data. It was generated for demonstration purposes only.

The cleaning script (`clean_leads.py`) is based on the same methods I used to solve a similar **real-world client problem**. It processes the dataset and outputs a **CRM-ready file** (`clean_leads.csv`) that is accurate, standardized, and deduplicated.

---

## Features

✔ Email normalization and validation (fix common errors, drop invalids)
✔ Phone number standardization (digits only, last 10 digits kept)
✔ Name capitalization and whitespace cleanup
✔ Location formatting (title case, removal of trailing ", USA")
✔ Duplicate removal (by email/phone)
✔ Final clean CSV ready for import into a CRM

---

## Usage

1. Install dependencies:

   ```bash
   pip install pandas
   ```

2. Run the cleaning script:

   ```bash
   python clean_leads.py
   ```

3. The output file `clean_leads.csv` will contain the cleaned leads, ready for import.

---

## Before & After Example

**Raw entry:**

```
Name: J. SMITH  
Email: JOHN.SMITH@@gmail.com  
Phone: (555) 123 4567  
Location: new york, usa
```

**Cleaned entry:**

```
Name: J. Smith  
Email: john.smith@gmail.com  
Phone: 5551234567  
Location: New York
```

---
