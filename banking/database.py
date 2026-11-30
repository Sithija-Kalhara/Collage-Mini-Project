
# ==================================================
# BANKING & FINANCE - NEON CYBER EDITION
# Filename: database.py
# ==================================================


# STEP 1: Import required libraries

import pandas as pd
import sqlite3
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.text import Text
from rich import box


# STEP 2: Create console

console = Console()


# STEP 3: Locate database file

db_path = (
    Path(__file__).resolve().parent
    / "Banking_Finance"
    / "01_Banking_Ready_to_Use.sqlite"
)


# STEP 4: Connect to SQLite database

conn = sqlite3.connect(
    db_path.as_uri() + "?mode=ro",
    uri=True
)


# STEP 5: Load Customers table

customers = pd.read_sql_query(
    "SELECT * FROM Customers", conn
)


# STEP 6: Load Branches table

branches = pd.read_sql_query(
    "SELECT * FROM Branches", conn
)


# STEP 7: Load Accounts table

accounts = pd.read_sql_query(
    "SELECT * FROM Accounts", conn
)


# STEP 8: Load Transactions table

transactions = pd.read_sql_query(
    "SELECT * FROM Transactions", conn
)


# STEP 9: Load TransactionAudits table

audits = pd.read_sql_query(
    "SELECT * FROM TransactionAudits", conn
)


# STEP 10: Close database connection

conn.close()


# ==================================================
# STEP 11: NEON CYBER COLOR CATEGORIES
# ==================================================

colors = {

    # Customers
    "CustomerID": "#00FFFF",
    "CustomerName": "#FF6E14",
    "City": "#5EC91C",
    "Age": "#A13AA1",

    # Branches
    "BranchID": "#00FFFF",
    "BranchName": "#BF5FFF",

    # Accounts
    "AccountID": "#00FFFF",
    "AccountName": "#00BFFF",
    "OpeningBalance": "#39FF14",

    # Transactions
    "TransactionID": "#00FFFF",
    "TransactionDate": "#FFFF00",
    "TransactionAmount": "#39FF14",

    # Transaction Audits
    "AuditID": "#00FFFF",
    "RiskScore": "#FF8C00",
    "ReviewNote": "#7DF9FF",

    # Calculated Results
    "TotalAmount": "#39FF14",
    "SecondHighestAmount": "#39FF14",
    "RecordCount": "#FFFF00",
    "TotalRecords": "#00FFFF",
    "ItemCount": "#FFFF00",
    "YearMonth": "#FFD700",
    "RevenueRank": "#FF77FF",

    # Database Summary
    "Table Name": "#00FFFF",
    "DataFrame": "#39FF14",
    "Rows": "#FFFF00",
    "Columns": "#FF77FF",

    # Status
    "Status": "#FFFFFF"
}


# Transaction status colors

status_colors = {
    "Completed": "bold #39FF14",
    "Pending": "bold #FFFF00",
    "Cancelled": "bold #FF3131",
    "Loaded": "bold #39FF14"
}


# ==================================================
# STEP 12: REUSABLE NEON CYBER TABLE FUNCTION
# ==================================================

def display_table(
    df,
    title="QUERY RESULT",
    show_count=True
):

    # Create colorful table

    table = Table(
        title=title,
        title_style="bold #F0ABFC",
        header_style="bold white on #581C87",
        border_style="#D946EF",
        row_styles=["on #090D18", "on #191329"],
        box=box.ROUNDED
    )

    # Automatically create columns

    for column in df.columns:

        alignment = (
            "right"
            if pd.api.types.is_numeric_dtype(df[column])
            else "left"
        )

        table.add_column(
            str(column),
            style=colors.get(column, "#FFFFFF"),
            justify=alignment
        )

    # Automatically add rows

    for row in df.itertuples(index=False, name=None):

        values = []

        for column, value in zip(df.columns, row):

            # Handle missing values

            if pd.isna(value):
                value = "NULL"

            value = str(value)

            # Apply category-based status colors

            if column == "Status":

                value = Text(
                    value,
                    style=status_colors.get(
                        value, "#FFFFFF"
                    )
                )

            else:
                value = Text(value)

            values.append(value)

        table.add_row(*values)

    # Display colorful table

    console.print()
    console.print(table)

    # Display number of result records

    if show_count:

        console.print(
            f"Total Records: {len(df)}",
            style="bold #39FF14"
        )


# ==================================================
# STEP 13: NEON CYBER DATABASE SUMMARY
# ==================================================

if __name__ == "__main__":

    # Create database summary DataFrame

    summary = pd.DataFrame([

        ["Customers", "customers",
         *customers.shape, "Loaded"],

        ["Branches", "branches",
         *branches.shape, "Loaded"],

        ["Accounts", "accounts",
         *accounts.shape, "Loaded"],

        ["Transactions", "transactions",
         *transactions.shape, "Loaded"],

        ["TransactionAudits", "audits",
         *audits.shape, "Loaded"]

    ], columns=[
        "Table Name",
        "DataFrame",
        "Rows",
        "Columns",
        "Status"
    ])

    # Display colorful database summary

    display_table(
        summary,
        "BANKING & FINANCE - NEON CYBER",
        show_count=False
    )

    # Display total tables

    console.print(
        f"Total Tables: {len(summary)}",
        style="bold #00FFFF"
    )

    # Display total database records

    console.print(
        f"Total Records: {summary['Rows'].sum()}",
        style="bold #FFFF00"
    )

    # Display success message

    console.print(
        "Database loaded successfully!",
        style="bold #39FF14"
    )

# ==================================================
# END OF DATABASE.PY
# ==================================================
