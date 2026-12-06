# Project 4: Workflow Automation Agent

## 1. Problem Statement

Inventory datasets may contain missing values, negative quantities, incorrect prices, and invalid status entries. Identifying these issues manually can be time-consuming. This project aims to automate inventory data validation and identify common data quality problems.

## 2. Objectives

- Load inventory data automatically.
- Identify missing quantity values.
- Detect negative quantities.
- Identify negative unit prices.
- Detect invalid inventory status values.
- Display data quality issues through a user-friendly interface.

## 3. Tools and Technologies

- Python
- Streamlit
- Pandas
- OpenPyXL
- Excel dataset

## 4. Approach

1. Created a sample inventory dataset using Python.
2. Generated sample inventory records for testing.
3. Used Pandas to load and process the inventory data.
4. Implemented validation checks to identify data quality issues.
5. Identified missing values, negative quantities, negative prices, and invalid status entries.
6. Developed a Streamlit interface to display the results.
7. Used an evaluation script to inspect the inventory data.

## 5. Testing and Results

The application was tested using a sample inventory dataset containing 20 records.

The dataset included intentional data quality problems such as:

- Missing quantity values.
- Negative quantities.
- Negative unit prices.
- Invalid inventory status values.

The evaluation script was executed to inspect the dataset and identify data quality issues.

Actual evaluation results and application screenshots are included as supporting evidence.

## 6. Limitations

- The project uses sample inventory data.
- The application checks only the validation rules implemented in the program.
- Some unusual data problems may not be detected.
- Incorrect validation rules may produce inaccurate results.
- Human review is required before making changes to actual inventory records.

## 7. Responsible Use

- Use authorised inventory data.
- Avoid including personal or confidential information.
- Review detected issues before correcting records.
- Maintain records of important changes.
- Obtain human approval before making important inventory updates.

## 8. Conclusion

The Workflow Automation Agent demonstrates how Python, Pandas, and Streamlit can be used to automate basic inventory data validation. It helps identify common data quality issues and reduces the effort required for manual checking. The project provides a simple approach to improving inventory data quality and supporting efficient workflows.

## 9. Future Enhancements

- Add more inventory validation rules.
- Support larger inventory datasets.
- Generate downloadable error reports.
- Add automated notifications for detected issues.
- Include human approval before applying corrections.