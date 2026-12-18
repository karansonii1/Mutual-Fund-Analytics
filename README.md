# Mutual Fund Analytics

## Project Overview
A data analytics project focused on analysing Indian mutual fund industry trends, scheme performance, investor transactions, NAV history, SIP inflows and portfolio holdings.

## Datasets
1. Benchmark Indices
2. Monthly SIP Inflows
3. Investor Transactions
4. Scheme Performance
5. Category Inflows
6. AUM by Fund House
7. Industry Folio Count
8. Portfolio Holdings
9. NAV History
10. Fund Master

## Project Structure
- data/raw/
- data/processed/
- notebooks/
- sql/
- dashboard/
- reports/
- data_ingestion.py
- live_nav_fetch.py
- requirements.txt
- README.md

## Data Processing
- CSV data ingestion using Python
- Data quality checks
- Duplicate validation
- Date validation
- Missing value inspection
- Processed datasets generation

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- SQL
- Google Colab

## How to Run
Install dependencies:
pip install -r requirements.txt

Run:
python data_ingestion.py

## Current Progress
- [x] Dataset collection
- [x] Initial data profiling
- [x] Duplicate validation
- [x] AMFI code matching
- [x] Data ingestion
- [x] Processed CSV generation
- [ ] Exploratory Data Analysis
- [ ] SQL analysis
- [ ] Dashboard development

## Project Status
Day 1 - Data collection, validation and ingestion completed.
