# Employee Data Analysis

A complete HR data analysis project built with Python and pandas.

## Project Overview
Analysed a dataset of 200 employees across 7 departments to uncover
insights on headcount, salary distribution, performance ratings and
staff attrition.

## Tools Used
- Python
- pandas
- matplotlib
- seaborn

## Key Findings
- Operations is the largest and highest paying department (avg 385,013 NGN)
- Admin has the highest average performance rating (3.35 out of 5.0)
- Finance underperforms relative to its salary rank
- Overall attrition rate is 37.5% - above healthy industry benchmarks
- Highest paid employee is a Receptionist - flagged as salary anomaly

## Project Structure
employee-data-analysis/
├── charts/           4 visualisation charts
├── data/             raw and cleaned CSV files
├── analysis.py       main analysis script
├── generate_data.py  mock data generator
└── report.txt        full insight report

## How to Run
pip install pandas matplotlib seaborn
python generate_data.py
python analysis.py

## Author
Olabamiji Nicholas
