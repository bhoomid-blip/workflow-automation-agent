import streamlit as st
import pandas as pd
from io import BytesIO
from pathlib import Path
from datetime import datetime

st.set_page_config(
    page_title="Workflow Automation Agent",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ Workflow Automation Agent")

st.write(
    "Upload a spreadsheet to automatically identify "
    "exceptions and generate a status report."
)

st.info(
    "The application checks missing values, negative "
    "quantities, invalid prices and unusual status values."
)


REQUIRED_COLUMNS = [
    "Order_ID",
    "Product",
    "Quantity",
    "Unit_Price",
    "Status"
]


def process_spreadsheet(df):

    df = df.copy()

    exceptions = []

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    # Check duplicate order IDs
    duplicate_mask = df["Order_ID"].duplicated(keep=False)

    for index in df[duplicate_mask].index:
        exceptions.append({
            "Row": index + 2,
            "Order_ID": df.loc[index, "Order_ID"],
            "Issue": "Duplicate Order ID",
            "Severity": "High"
        })

    # Check missing values
    for column in REQUIRED_COLUMNS:

        for index in df[df[column].isna()].index:

            exceptions.append({
                "Row": index + 2,
                "Order_ID": df.loc[index, "Order_ID"],
                "Issue": f"Missing value in {column}",
                "Severity": "High"
            })

    # Check numeric values
    quantity = pd.to_numeric(
        df["Quantity"],
        errors="coerce"
    )

    price = pd.to_numeric(
        df["Unit_Price"],
        errors="coerce"
    )

    for index in df.index:

        if pd.notna(quantity.loc[index]) and quantity.loc[index] < 0:

            exceptions.append({
                "Row": index + 2,
                "Order_ID": df.loc[index, "Order_ID"],
                "Issue": "Negative quantity",
                "Severity": "High"
            })

        if pd.notna(price.loc[index]) and price.loc[index] < 0:

            exceptions.append({
                "Row": index + 2,
                "Order_ID": df.loc[index, "Order_ID"],
                "Issue": "Negative unit price",
                "Severity": "High"
            })

        if pd.isna(quantity.loc[index]):

            if pd.notna(df.loc[index, "Quantity"]):

                exceptions.append({
                    "Row": index + 2,
                    "Order_ID": df.loc[index, "Order_ID"],
                    "Issue": "Invalid quantity format",
                    "Severity": "High"
                })

        if pd.isna(price.loc[index]):

            if pd.notna(df.loc[index, "Unit_Price"]):

                exceptions.append({
                    "Row": index + 2,
                    "Order_ID": df.loc[index, "Order_ID"],
                    "Issue": "Invalid price format",
                    "Severity": "High"
                })

    # Check order status
    valid_statuses = [
        "Completed",
        "Pending",
        "Cancelled"
    ]

    for index in df.index:

        status = df.loc[index, "Status"]

        if pd.notna(status) and status not in valid_statuses:

            exceptions.append({
                "Row": index + 2,
                "Order_ID": df.loc[index, "Order_ID"],
                "Issue": "Invalid order status",
                "Severity": "Medium"
            })

    exception_df = pd.DataFrame(
        exceptions,
        columns=["Row", "Order_ID", "Issue", "Severity"]
    )

    # Generate status note
    total = len(df)
    issue_count = len(exception_df)

    if issue_count == 0:

        status = "SUCCESS"
        message = "All spreadsheet records passed validation."

    else:

        status = "ATTENTION REQUIRED"

        message = (
            f"{issue_count} exceptions were detected "
            f"across {total} records. Please review the flagged rows."
        )

    report = f"""
WORKFLOW AUTOMATION STATUS REPORT
=================================

Date: {datetime.now().strftime("%d-%m-%Y %H:%M")}

Total Records: {total}

Total Exceptions: {issue_count}

Status: {status}

Summary:
{message}

Recommended Action:
Review the exception list and correct the affected
spreadsheet records before processing.

This report was generated automatically.
"""

    return exception_df, report


st.sidebar.header("Upload Spreadsheet")

uploaded_file = st.sidebar.file_uploader(
    "Upload Excel or CSV",
    type=["xlsx", "csv"]
)


if uploaded_file is not None:

    try:

        if uploaded_file.name.endswith(".csv"):

            df = pd.read_csv(uploaded_file)

        else:

            df = pd.read_excel(uploaded_file)

        st.success("Spreadsheet uploaded successfully!")

    except Exception as error:

        st.error(f"Unable to read spreadsheet: {error}")
        st.stop()

else:

    sample_path = Path("data/sample_inventory.xlsx")

    if sample_path.exists():

        df = pd.read_excel(sample_path)

        st.info(
            "Showing sample inventory data. "
            "Upload your own spreadsheet using the sidebar."
        )

    else:

        st.warning(
            "Please upload a spreadsheet or generate sample data."
        )

        st.stop()


st.subheader("Original Spreadsheet")

st.dataframe(
    df,
    use_container_width=True
)


try:

    exceptions, report = process_spreadsheet(df)

except Exception as error:

    st.error(f"Processing error: {error}")
    st.stop()


st.subheader("Processing Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))

col2.metric("Total Exceptions", len(exceptions))

col3.metric(
    "Clean Records",
    max(0, len(df) - len(
        exceptions["Row"].unique()
    ) if not exceptions.empty else len(df))
)


st.subheader("Exception Report")

if exceptions.empty:

    st.success("No exceptions found!")

else:

    st.warning("Exceptions detected. Please review below.")

    st.dataframe(
        exceptions,
        use_container_width=True
    )


st.subheader("Automated Status Note")

st.code(report)

st.download_button(
    "Download Status Report",
    data=report,
    file_name="workflow_status_report.txt",
    mime="text/plain"
)


output = BytesIO()

with pd.ExcelWriter(
    output,
    engine="openpyxl"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Original Data",
        index=False
    )

    exceptions.to_excel(
        writer,
        sheet_name="Exceptions",
        index=False
    )

output.seek(0)

st.download_button(
    "Download Processed Excel",
    data=output,
    file_name="processed_inventory.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)


st.caption(
    "Workflow Automation Agent | Structured output and error handling"
)