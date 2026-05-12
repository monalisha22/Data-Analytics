# Data-Analytics
**Automated Superstore Analytics Pipeline**
A modular data engineering project automating the end-to-end flow of Superstore data. Features include daily 8:00 AM task scheduling, automated data health reporting, and SQL-driven profitability analysis of regional and CRM segments to support data-driven decision-making.

**Project Overview**
This project automates the processing of the SampleSuperstore dataset to identify critical business drivers. It handles data cleaning, pushes refined data into a local SQL database, and generates visual reports on regional performance and customer segments.

**Key Analysis Goals:**
Regional Profitability: Identifying the Top 5 and Bottom 5 regions and sub-categories to pinpoint growth opportunities and operational losses.

Customer Segmentation (CRM): Analyzing profit margins across different Ship Modes (First Class, Second Class, Same Day, and Standard Class) to evaluate service-level profitability.

**Tech Stack**
Language: Python 3.11.9

Data Manipulation: Pandas

Database: SQLite3 

Visualization: Matplotlib, Seaborn

Automation: Windows Task Scheduler 

**How the Automation Works**
The project uses a modular architecture to ensure scalability and maintainability:

File Integrity Check: The system checks the SampleSuperstore.csv timestamp. If no new data has been added in the last 24 hours, the pipeline hibernates to save resources.

ETL Process:

Extract: Loads raw data from CSV.

Transform: Cleans duplicates, handles missing values, and calculates Profit Margins via SQL queries.

Load: Updates a local SQLite database (superstore_data.db).

Visualization: Generates high-resolution PNG charts showing regional "Top vs. Bottom" performers and "Service level" profitability.

Scheduling: Configured to trigger daily at 08:00 AM via Windows Task Scheduler.

**Project Structure**
main.py: The orchestrator that manages the flow and executes the daily update logic.

app.py: Contains the core logic for data cleaning, SQL database connections, and the file-change verification system.

visualise.py: Dedicated module for generating professional seaborn charts and saving reports.
