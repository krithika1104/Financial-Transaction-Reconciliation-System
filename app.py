import streamlit as st
import pandas as pd
import sqlite3
from io import BytesIO
from decimal import Decimal, InvalidOperation

st.set_page_config(
    page_title="Financial Reconciliation System",
    page_icon="📊",
    layout="wide"
)

st.title("Financial Transaction Reconciliation System")

st.caption(
    "Financial Operations | Data Validation | Discrepancy Analysis"
)

# Upload financial records

internal_file = st.sidebar.file_uploader(
    "Upload Internal Records",
    type=["csv"]
)

bank_file = st.sidebar.file_uploader(
    "Upload Bank Records",
    type=["csv"]
)


# Data validation

def validate_data(df):

    required_columns = {
        "Transaction_ID", "Date", "Amount"
    }

    if not required_columns.issubset(df.columns):
        raise ValueError(
            "Required columns: Transaction_ID, Date, Amount"
        )

    df = df.copy()

    df["Transaction_ID"] = (
        df["Transaction_ID"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    if (
        df["Transaction_ID"].isna().any()
        or df["Transaction_ID"].eq("").any()
    ):
        raise ValueError("Invalid transaction IDs.")

    df["Date"] = pd.to_datetime(
        df["Date"], errors="coerce"
    )

    if df["Date"].isna().any():
        raise ValueError("Invalid transaction dates.")

    def to_paise(value):
        try:
            amount = Decimal(str(value))

            if not amount.is_finite():
                raise ValueError()

            paise = amount * 100

            if paise != paise.to_integral_value():
                raise ValueError()

            return int(paise)

        except (InvalidOperation, ValueError):
            raise ValueError("Invalid transaction amount.")

    df["Amount_Paise"] = df["Amount"].apply(to_paise)

    df["Amount"] = df["Amount_Paise"] / 100

    return df


# Reconciliation function

def reconcile(internal, bank):

    # Identify duplicate transaction IDs

    internal_duplicates = internal[
        internal.duplicated(
            "Transaction_ID", keep=False
        )
    ].copy()

    bank_duplicates = bank[
        bank.duplicated(
            "Transaction_ID", keep=False
        )
    ].copy()

    internal_duplicates["Source"] = "Internal"
    bank_duplicates["Source"] = "Bank"

    duplicates = pd.concat(
        [internal_duplicates, bank_duplicates],
        ignore_index=True
    )

    duplicate_ids = set(
        duplicates["Transaction_ID"]
    )

    # Exclude ambiguous duplicate IDs from matching

    internal_clean = internal[
        ~internal["Transaction_ID"].isin(duplicate_ids)
    ]

    bank_clean = bank[
        ~bank["Transaction_ID"].isin(duplicate_ids)
    ]

    # Compare both financial datasets

    result = pd.merge(
        internal_clean,
        bank_clean,
        on="Transaction_ID",
        how="outer",
        suffixes=("_Internal", "_Bank"),
        indicator=True,
        validate="one_to_one"
    )

    result["Difference"] = (
        result["Amount_Paise_Internal"].fillna(0)
        - result["Amount_Paise_Bank"].fillna(0)
    ) / 100

    def identify_status(row):

        if row["_merge"] == "left_only":
            return "Missing in Bank"

        if row["_merge"] == "right_only":
            return "Missing in Internal Records"

        if (
            row["Amount_Paise_Internal"]
            != row["Amount_Paise_Bank"]
        ):
            return "Amount Mismatch"

        if row["Date_Internal"] != row["Date_Bank"]:
            return "Date Mismatch"

        return "Matched"

    result["Status"] = result.apply(
        identify_status, axis=1
    )

    result = result.drop(
        columns=[
            "_merge",
            "Amount_Paise_Internal",
            "Amount_Paise_Bank"
        ]
    )

    return result, duplicates


# Save results into SQL database

def save_to_database(result, duplicates):

    with sqlite3.connect("reconciliation.db") as conn:

        result.to_sql(
            "reconciliation_results",
            conn,
            if_exists="replace",
            index=False
        )

        duplicates.to_sql(
            "duplicate_transactions",
            conn,
            if_exists="replace",
            index=False
        )


# Generate Excel report

def generate_excel(result, duplicates):

    output = BytesIO()

    summary = (
        result["Status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Count")
    )

    with pd.ExcelWriter(
        output, engine="openpyxl"
    ) as writer:

        summary.to_excel(
            writer,
            sheet_name="Summary",
            index=False
        )

        result.to_excel(
            writer,
            sheet_name="All Transactions",
            index=False
        )

        result[
            result["Status"] == "Matched"
        ].to_excel(
            writer,
            sheet_name="Matched",
            index=False
        )

        result[
            result["Status"] != "Matched"
        ].to_excel(
            writer,
            sheet_name="Discrepancies",
            index=False
        )

        duplicates.to_excel(
            writer,
            sheet_name="Duplicates",
            index=False
        )

    return output.getvalue()


# Dashboard

if internal_file is not None and bank_file is not None:

    try:

        internal = validate_data(
            pd.read_csv(internal_file)
        )

        bank = validate_data(
            pd.read_csv(bank_file)
        )

        result, duplicates = reconcile(
            internal, bank
        )

        save_to_database(result, duplicates)

        matched = (
            result["Status"] == "Matched"
        ).sum()

        mismatched = (
            result["Status"] == "Amount Mismatch"
        ).sum()

        missing = result["Status"].isin([
            "Missing in Bank",
            "Missing in Internal Records"
        ]).sum()

        duplicate_count = (
            duplicates["Transaction_ID"].nunique()
        )

        total_ids = len(result) + duplicate_count

        match_rate = (
            matched / total_ids * 100
            if total_ids else 0
        )

        # KPI cards

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric(
            "Unique Transactions", total_ids
        )

        col2.metric("Matched", matched)

        col3.metric("Amount Mismatches", mismatched)

        col4.metric("Missing", missing)

        col5.metric("Duplicate IDs", duplicate_count)

        st.metric(
            "Reconciliation Rate",
            f"{match_rate:.2f}%"
        )

        # Reconciliation chart

        st.subheader("Reconciliation Overview")

        chart_data = result["Status"].value_counts()

        if duplicate_count:
            chart_data.loc["Duplicate IDs"] = duplicate_count

        st.bar_chart(chart_data)

        # Display results

        st.subheader("Transaction Records")

        selected_status = st.selectbox(
            "Filter by Status",
            ["All"] + sorted(
                result["Status"].unique().tolist()
            )
        )

        if selected_status == "All":
            filtered = result
        else:
            filtered = result[
                result["Status"] == selected_status
            ]

        st.dataframe(
            filtered,
            use_container_width=True
        )

        # Duplicate records

        st.subheader("Duplicate Transactions")

        if duplicates.empty:
            st.success("No duplicate transactions found.")
        else:
            st.warning("Duplicate transactions detected.")

            st.dataframe(
                duplicates,
                use_container_width=True
            )

        # SQL analysis

        st.subheader("SQL Reconciliation Summary")

        with sqlite3.connect(
            "reconciliation.db"
        ) as conn:

            sql_summary = pd.read_sql_query(
                """
                SELECT
                    Status,
                    COUNT(*) AS Transaction_Count,
                    ROUND(
                        SUM(ABS(Difference)), 2
                    ) AS Total_Absolute_Difference
                FROM reconciliation_results
                GROUP BY Status
                """,
                conn
            )

        st.dataframe(
            sql_summary,
            use_container_width=True
        )

        # Download report

        st.download_button(
            label="Download Excel Reconciliation Report",
            data=generate_excel(result, duplicates),
            file_name="reconciliation_report.xlsx",
            mime=(
                "application/vnd.openxmlformats-"
                "officedocument.spreadsheetml.sheet"
            )
        )

    except Exception as e:

        st.error(f"Error: {e}")

else:

    st.info(
        "Upload internal and bank CSV records "
        "from the sidebar to begin reconciliation."
    )