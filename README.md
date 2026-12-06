# Workflow Automation Agent

## Project Description

Workflow Automation Agent is a Python application
that reads spreadsheet data, detects exceptions
and generates an automated status report.

## Features

1. Upload Excel and CSV spreadsheets.
2. Validate required columns.
3. Detect missing values.
4. Detect duplicate order IDs.
5. Identify negative quantities and prices.
6. Identify invalid order statuses.
7. Generate automated status notes.
8. Download exception reports.
9. Export processed Excel files.

## Technologies Used

- Python
- Streamlit
- Pandas
- OpenPyXL

## Working

The user uploads a spreadsheet.

The application reads the spreadsheet.

It checks the records against predefined rules.

Exceptions are displayed in a structured table.

A status report is generated automatically.

The user can download the processed results.

## Installation

pip install -r requirements.txt

## Generate Sample Data

python create_sample_data.py

## Run Application

python -m streamlit run app.py

## Evaluation

python evaluate.py

## Responsible Use

The application flags possible data issues.
Users should verify flagged records before
making business decisions.