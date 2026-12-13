import pandas as pd

internal_data = {
    "Transaction_ID": [
        "TXN001", "TXN002", "TXN003", "TXN004",
        "TXN005", "TXN006", "TXN007", "TXN008"
    ],
    "Date": ["2026-12-01"] * 8,
    "Amount": [
        5000, 12000, 7500, 20000,
        3500, 9000, 15000, 6000
    ]
}

bank_data = {
    "Transaction_ID": [
        "TXN001", "TXN002", "TXN003", "TXN004",
        "TXN006", "TXN007", "TXN007", "TXN009"
    ],
    "Date": ["2026-12-01"] * 8,
    "Amount": [
        5000, 12000, 7000, 20000,
        9500, 15000, 15000, 4000
    ]
}

pd.DataFrame(internal_data).to_csv(
    "internal_records.csv", index=False
)

pd.DataFrame(bank_data).to_csv(
    "bank_records.csv", index=False
)

print("Sample financial datasets generated successfully!")