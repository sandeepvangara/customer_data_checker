# Customer Data Checker

A simple Streamlit project for checking customer CSV records.

## Required CSV columns
`name, phone, email, PAN, city`

## Features
- Upload a customer CSV file.
- Cleans phone numbers by removing spaces, dashes, brackets and an optional +91 prefix.
- Checks phone number, email, PAN format, empty names and duplicate rows.
- Displays a summary and a table of rows with problems.
- Downloads cleaned records and an error report as separate CSV files.

## Run locally
1. Install Python.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal (usually http://localhost:8501).

## Note
The cleaned CSV contains only rows that pass all checks. The error report includes the original CSV row number and the reason(s) for each flagged row.
