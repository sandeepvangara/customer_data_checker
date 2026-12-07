# Customer Data Checker
### Customer Record Validation and Data Cleaning System

A simple and practical application designed to improve customer data quality by identifying invalid, incomplete and duplicate records. The system allows users to upload customer data in CSV format, automatically validates the records and generates separate files containing clean data and validation errors.

The project focuses on making data validation easier, reducing manual checking and maintaining better data accuracy through a user-friendly interface.

---

## 1. Project Overview

Customer information is an important part of almost every organization. However, customer datasets often contain incorrect phone numbers, invalid email addresses, improperly formatted PAN numbers, empty fields and duplicate records.

Checking these records manually can take time and may lead to mistakes.

**Customer Data Checker** addresses this problem through an automated validation process. Users can upload a CSV file, and the application checks each customer record against predefined validation rules.

After processing, the application displays a summary of the dataset, identifies records containing errors and provides downloadable cleaned data and error reports.

## 2. Project Objectives

The main objectives of this project are:

- To automate customer data validation.
- To identify incorrect and incomplete customer information.
- To detect duplicate customer records.
- To standardize Indian mobile phone number formats.
- To improve overall data accuracy and consistency.
- To generate separate reports for valid and invalid records.
- To provide a simple interface for users without requiring programming knowledge.

## 3. Technologies Used

The project uses Python and its supporting libraries to perform data processing and validation.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pandas | CSV reading, processing and data manipulation |
| Regular Expressions (Regex) | Phone, email and PAN validation |
| CSV | Input and output data format |
| HTML & CSS | Custom application styling |

### Technology Explanation

**Python:** Handles the main application logic, validation rules and data processing.

**Streamlit:** Creates the interactive web interface, including file uploads, dashboard metrics, data tables and download options.

**Pandas:** Reads customer records from CSV files, processes the data, identifies duplicates and generates cleaned datasets.

**Regular Expressions:** Checks whether phone numbers, email addresses and PAN numbers follow their expected formats.

**CSV:** Acts as the input format for customer records and the output format for generated reports.

## 4. System Requirements

### Hardware Requirements
- Processor: Intel Core i3 or equivalent and above
- RAM: Minimum 4 GB
- Storage: 200 MB of available space
- Operating System: Windows, Linux or macOS

### Software Requirements
- Python 3.9 or above
- Visual Studio Code or any Python-compatible editor
- Streamlit
- Pandas
- Modern web browser
- Terminal or Command Prompt

## 5. Project Architecture

The application follows a straightforward data-processing workflow.

```text
        USER
          |
          v
   Upload Customer CSV
          |
          v
     Streamlit UI
          |
          v
      Pandas
   Read CSV Records
          |
          v
     Data Cleaning
          |
          v
    Data Validation
          |
    +-----+------+
    |            |
    v            v
 Valid Records  Invalid Records
    |            |
    v            v
 Cleaned CSV   Error Report
    |            |
    +------+-----+
           |
           v
     Download Results
```

## 6. Working Methodology

The application processes customer records through the following steps.

### Step 1: CSV File Upload

The user uploads a customer dataset through the Streamlit file uploader.

The application reads the uploaded file using Pandas.

### Step 2: Data Preprocessing

Before validation, the application standardizes the records.

- Removes unnecessary spaces.
- Converts PAN values into uppercase.
- Removes spaces, hyphens and brackets from phone numbers.
- Removes the optional Indian +91 country code.

### Step 3: Data Validation

Each customer record is checked using predefined validation rules.

**Name Validation**
- Checks whether the customer name is empty.

**Phone Number Validation**
- Checks whether the phone number contains exactly 10 digits after cleanup.
- Supports phone numbers entered with an optional +91 prefix.

**Email Validation**
- Checks the email address against a predefined regular expression.

**PAN Validation**
- Checks the expected PAN format: five uppercase letters, four digits and one uppercase letter.

**Duplicate Detection**
- Identifies identical complete customer records using Pandas duplicate detection.

### Step 4: Error Identification

If a record fails one or more validation checks, the application identifies the issue and includes the relevant reason in the error report.

### Step 5: Result Generation

The application separates records into two categories:

- Clean Records: Records that pass all implemented validation checks.
- Invalid Records: Records that contain one or more validation issues.

### Step 6: Report Download

Users can download two separate CSV files:

1. `cleaned_customers.csv`
2. `customer_errors.csv`

The error report includes the original CSV row number and the reasons for validation failure.

## 7. Key Features

- **CSV File Upload:** Upload customer datasets directly through the application.
- **Automatic Data Cleaning:** Standardizes phone numbers and PAN values.
- **Phone Validation:** Identifies phone numbers that do not contain exactly 10 digits after cleanup.
- **Email Validation:** Detects incorrectly formatted email addresses.
- **PAN Validation:** Checks PAN number formatting.
- **Empty Field Detection:** Identifies records with missing customer names.
- **Duplicate Detection:** Finds identical customer records.
- **Validation Dashboard:** Displays total records, records with problems and clean records.
- **Error Reporting:** Shows individual errors with their corresponding reasons.
- **CSV Export:** Downloads cleaned records and error reports separately.

## 8. Application Workflow

The application is designed to be simple and user-friendly.

1. Start the application.
2. Open the application in a web browser.
3. Upload a customer CSV file.
4. Wait for the validation process to complete.
5. Review the dashboard summary.
6. Examine the records requiring attention.
7. Download the cleaned dataset.
8. Download the error report for further review.

## 9. Sample Input Dataset

The CSV file must contain the following columns:

| Column | Description |
|---|---|
| name | Customer name |
| phone | Customer mobile number |
| email | Customer email address |
| PAN | Customer PAN number |
| city | Customer city |

Example:

```csv
name,phone,email,PAN,city
Arjun Kumar,9876543210,arjun@gmail.com,ABCDE1234F,Chennai
Priya Sharma,+91 98765-43210,priya@gmail.com,FGHIJ5678K,Bengaluru
Rahul Verma,12345,rahul@gmail.com,KLMNO1234P,Hyderabad
```

The application processes these records and identifies entries that do not satisfy its validation rules.

## 10. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Hackerpoorna/Customer-Data-Checker.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Customer-Data-Checker
```

### Step 3: Install Required Libraries

```bash
pip install streamlit pandas
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open the Application

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open this address in your browser to access the application.

## 11. Expected Output

After uploading a CSV file, the application displays:

- Total number of customer records.
- Number of records containing validation problems.
- Number of clean records.
- A table showing invalid records and their error reasons.
- A download option for cleaned customer data.
- A download option for the error report.

This makes it easier to understand the quality of the uploaded dataset and identify records that require correction.

## 12. Advantages

- Reduces manual data verification.
- Improves customer data consistency.
- Identifies common formatting errors.
- Provides a simple and accessible interface.
- Generates downloadable reports.
- Saves time when processing customer datasets.
- Can be extended with additional validation rules.

## 13. Current Limitations

The current implementation is designed as a CSV-based validation application.

- It does not currently use a connected MySQL or other database server.
- It validates data formats rather than verifying whether customer information is genuine.
- Email addresses are not checked for actual mailbox existence.
- PAN numbers are checked for format, not verified against government records.
- Duplicate detection currently checks identical complete rows rather than identifying customers using a unique customer ID.

## 14. Future Enhancements

The project can be extended with additional capabilities:

- MySQL database integration for persistent customer record storage.
- User authentication and role-based access.
- Advanced duplicate detection using phone numbers or customer IDs.
- Additional validation rules for customer information.
- Real-time database validation.
- Export reports in Excel and PDF formats.
- Search, filtering and customer record management.
- Data analytics and visual reporting dashboards.

## 15. Conclusion

Customer Data Checker provides a practical approach to identifying and managing common customer data quality issues.

By combining Python, Pandas, Streamlit and regular expressions, the application automates basic validation tasks and makes the process easier for users.

The project demonstrates how simple programming techniques can be applied to solve real-world data management problems. Its modular structure also provides opportunities for future development, including database integration and advanced data management features.

---

## Author

**Poornachandra Vatambedu**

Cybersecurity Graduate | Python Developer | Technology Enthusiast

GitHub: [@Hackerpoorna](https://github.com/Hackerpoorna)

---

## License

This project is developed for educational and demonstration purposes. You are welcome to explore, learn from and extend the implementation.
