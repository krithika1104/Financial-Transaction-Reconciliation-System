# Financial-Transaction-Reconciliation-System
An automated Financial Transaction Reconciliation System built using Python, SQL, Pandas and Streamlit to compare financial records, detect discrepancies, identify missing and duplicate transactions, ensure data integrity, and generate Excel reconciliation reports through an interactive dashboard.

## Project Overview

Financial reconciliation is an essential process in banking, asset management, and financial operations. It ensures that financial records across different systems are accurate, consistent, and reliable.

This project simulates a financial reconciliation workflow using Python, SQL, Pandas, and Streamlit to automate transaction matching and discrepancy identification, reducing the need for manual verification.

## Key Features

- Automated financial transaction reconciliation
- Internal and external bank record comparison
- Missing transaction identification
- Duplicate transaction detection
- Amount and date discrepancy analysis
- Financial data validation
- Interactive reconciliation dashboard
- SQL-based data storage and reporting
- Transaction filtering based on reconciliation status
- Downloadable Excel reconciliation reports
- Reconciliation performance metrics

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application and reconciliation logic |
| Pandas | Data cleaning, processing and validation |
| SQL | Financial data analysis and reporting |
| SQLite | Database management |
| Streamlit | Interactive dashboard |
| OpenPyXL | Excel report generation |
| Microsoft Excel | Financial reporting |
| Git & GitHub | Version control |

## System Workflow

```mermaid
flowchart TD
    A[Internal Transaction Records] --> C[Data Validation]
    B[External Bank Records] --> C
    C --> D[Data Cleaning and Processing]
    D --> E[Duplicate Detection]
    E --> F[Reconciliation Engine]
    F --> G[Matched Transactions]
    F --> H[Amount and Date Discrepancies]
    F --> I[Missing Transactions]
    G --> J[SQLite Database]
    H --> J
    I --> J
    E --> J
    J --> K[Interactive Dashboard]
    J --> L[Excel Reconciliation Report]
```

## Reconciliation Categories

| Status | Description |
|---|---|
| Matched | Transaction details match across both records |
| Amount Mismatch | Transaction amounts differ between records |
| Date Mismatch | Transaction dates differ between records |
| Missing in Bank | Transaction exists only in internal records |
| Missing in Internal Records | Transaction exists only in bank records |
| Duplicate | Repeated transaction IDs detected |

## Dashboard Screenshots

### 1. Financial Reconciliation Dashboard

![Dashboard](screenshots/dashboard.png)

### 2. Reconciliation Overview

![Reconciliation Overview](screenshots/overview.png)

### 3. Transaction Records and Discrepancy Analysis

![Transaction Records](screenshots/transactions.png)

### 4. Duplicate Transaction Detection

![Duplicate Detection](screenshots/duplicates.png)

### 5. SQL Reconciliation Summary

![SQL Summary](screenshots/sql_summary.png)

### 6. Excel Reconciliation Report

![Excel Report](screenshots/excel_report.png)

## Sample Reconciliation Results

The following results are based on the synthetic financial datasets included in the project.

| Metric | Result |
|---|---:|
| Total Unique Transaction IDs | 9 |
| Matched Transactions | 3 |
| Amount Mismatches | 2 |
| Missing Transactions | 3 |
| Duplicate Transaction IDs | 1 |
| Reconciliation Rate | 33.33% |

The sample dataset intentionally includes discrepancies to demonstrate the system's detection capabilities.

## Project Structure

```text
Financial-Transaction-Reconciliation-System/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── internal_records.csv
├── bank_records.csv
├── README.md
├── .gitignore
│
└── screenshots/
    ├── dashboard.png
    ├── overview.png
    ├── transactions.png
    ├── duplicates.png
    ├── sql_summary.png
    └── excel_report.png
```

## Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/krithika1104/Financial-Transaction-Reconciliation-System.git
```

### Step 2: Navigate to the project directory

```bash
cd Financial-Transaction-Reconciliation-System
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Generate sample financial datasets

```bash
python generate_data.py
```

### Step 5: Run the application

```bash
streamlit run app.py
```

### Step 6: Upload financial records

Upload the following CSV files through the application sidebar:

- internal_records.csv
- bank_records.csv

The application automatically processes the records, identifies discrepancies, displays reconciliation results, and provides an option to download the Excel report.

## Excel Report Generation

The application generates a structured Excel workbook containing:

- Reconciliation Summary
- All Transactions
- Matched Transactions
- Discrepancies
- Duplicate Transactions

These reports support financial data verification, operational reporting, and discrepancy analysis.

## Business Applications

- Banking and Financial Operations
- Asset and Wealth Management
- Financial Data Validation
- Transaction Reconciliation
- Operational Risk Identification
- Financial Reporting
- Discrepancy Analysis
- Process Automation
- Data Integrity Management

## Skills Demonstrated

- Financial reconciliation fundamentals
- Analytical problem-solving
- Data cleaning and validation
- SQL queries and database management
- Financial discrepancy analysis
- Process automation
- Dashboard development
- Structured financial reporting
- Attention to detail

## Future Enhancements

- SMA investment position reconciliation
- Cash and securities reconciliation
- Account-level portfolio comparison
- Automated discrepancy resolution workflow
- Historical reconciliation tracking
- Multi-currency transaction support
- Role-based access control
- Automated email alerts for discrepancies
- Audit trail and exception management

## Disclaimer

This project is developed for educational and demonstration purposes using synthetic financial data. It is a prototype designed to demonstrate financial reconciliation, data validation, and operational reporting concepts.

No confidential banking or customer information is used.

## Author

**S Krithika**

B.Tech Computer Science and Engineering  
SRM Institute of Science and Technology, Ramapuram

- GitHub: https://github.com/krithika1104
- LinkedIn: https://www.linkedin.com/in/krithika-s-248b84347

---

If you find this project useful, consider giving the repository a star.
