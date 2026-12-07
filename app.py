
import streamlit as st
import pandas as pd
import re

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Customer Data Checker",
    layout="wide"
)

# CUSTOM DARK THEME
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

.stApp {
    background: #0b1020;
    color: #edf2ff;
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
}

.hero {
    text-align: center;
    padding: 35px 15px;
    background: linear-gradient(135deg,#17243b,#171b35);
    border: 1px solid #293752;
    border-radius: 20px;
    margin-bottom: 30px;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    font-size: 40px;
    font-weight: 800;
    background: linear-gradient(90deg,#ffffff,#55d6e8,#a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #a5b4cc;
}

h2, h3 {
    font-family: 'Manrope', sans-serif !important;
}

div[data-testid="stMetric"] {
    background: #17243b;
    border: 1px solid #30415d;
    padding: 18px;
    border-radius: 15px;
}

div[data-testid="stMetricValue"] {
    color: #55d6e8;
    font-weight: 800;
}

div[data-testid="stFileUploader"] {
    background: #121a2d;
    padding: 15px;
    border-radius: 15px;
    border: 1px dashed #55d6e8;
}

.stDownloadButton button {
    background: linear-gradient(90deg,#256b82,#51418d);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    color: white;
    border: 1px solid #55d6e8;
}

[data-testid="stDataFrame"] {
    border: 1px solid #30415d;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# PROJECT HEADER
st.markdown("""
<div class="hero">
    <h1>Customer Data Checker</h1>
    <p>Customer Record Validation and Data Cleaning System</p>
</div>
""", unsafe_allow_html=True)

st.write("Upload customer records to validate, identify errors and clean your data.")

REQUIRED_COLUMNS = ["name", "phone", "email", "pan", "city"]


# PHONE CLEANING
def clean_phone(value):
    phone = re.sub(r"[\s\-()]", "", str(value).strip())

    if phone.startswith("+91"):
        phone = phone[3:]
    elif phone.startswith("91") and len(phone) == 12:
        phone = phone[2:]

    return phone


# EMAIL VALIDATION
def validate_email(value):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    return bool(re.fullmatch(pattern, str(value).strip()))


# PAN VALIDATION
def validate_pan(value):
    pattern = r"[A-Z]{5}[0-9]{4}[A-Z]"
    return bool(re.fullmatch(pattern, str(value).strip().upper()))


# FILE UPLOAD
st.subheader("Upload Customer CSV")

uploaded_file = st.file_uploader(
    "Choose your customer CSV file",
    type=["csv"]
)


if uploaded_file is not None:

    try:
        data = pd.read_csv(uploaded_file, dtype=str).fillna("")

        data.columns = [
            str(col).strip().lower()
            for col in data.columns
        ]

        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in data.columns
        ]

        if missing:
            st.error("Missing columns: " + ", ".join(missing))
            st.info("Required: name, phone, email, PAN, city")

        else:

            data = data[REQUIRED_COLUMNS].copy()

            data["name"] = data["name"].str.strip()
            data["email"] = data["email"].str.strip()
            data["pan"] = data["pan"].str.strip().str.upper()
            data["city"] = data["city"].str.strip()
            data["phone"] = data["phone"].apply(clean_phone)

            issues = []

            duplicate_rows = data.duplicated(keep="first")

            for index, row in data.iterrows():

                reasons = []

                if not row["name"]:
                    reasons.append("Name is empty")

                if not re.fullmatch(r"\d{10}", row["phone"]):
                    reasons.append("Invalid phone number")

                if not validate_email(row["email"]):
                    reasons.append("Invalid email")

                if not validate_pan(row["pan"]):
                    reasons.append("Invalid PAN")

                if duplicate_rows.iloc[index]:
                    reasons.append("Duplicate record")

                if reasons:
                    issues.append({
                        "Row Number": index + 2,
                        "Name": row["name"],
                        "Phone": row["phone"],
                        "Email": row["email"],
                        "PAN": row["pan"],
                        "City": row["city"],
                        "Reason": ", ".join(reasons)
                    })

            error_data = pd.DataFrame(
                issues,
                columns=[
                    "Row Number", "Name", "Phone",
                    "Email", "PAN", "City", "Reason"
                ]
            )

            bad_indexes = {
                item["Row Number"] - 2
                for item in issues
            }

            clean_data = data.drop(
                index=list(bad_indexes)
            ).reset_index(drop=True)

            # DASHBOARD SUMMARY
            st.subheader("Validation Dashboard")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Records", len(data))
            col2.metric("Invalid Records", len(error_data))
            col3.metric("Clean Records", len(clean_data))

            # ERROR REPORT
            st.subheader("Data Validation Results")

            if error_data.empty:
                st.success("All records are valid!")
            else:
                st.dataframe(
                    error_data,
                    use_container_width=True,
                    hide_index=True
                )

            # DOWNLOAD SECTION
            st.subheader("Download Reports")

            clean_csv = clean_data.to_csv(
                index=False
            ).encode("utf-8-sig")

            errors_csv = error_data.to_csv(
                index=False
            ).encode("utf-8-sig")

            col1, col2 = st.columns(2)

            with col1:
                st.download_button(
                    "Download Cleaned Data",
                    data=clean_csv,
                    file_name="cleaned_customers.csv",
                    mime="text/csv",
                    use_container_width=True
                )

            with col2:
                st.download_button(
                    "Download Error Report",
                    data=errors_csv,
                    file_name="customer_errors.csv",
                    mime="text/csv",
                    use_container_width=True
                )

    except Exception as error:
        st.error(f"Error processing file: {error}")

else:
    st.info("Upload a CSV file to start customer data validation.")
