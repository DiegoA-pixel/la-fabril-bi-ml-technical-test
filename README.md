# La Fabril – BI & Machine Learning Technical Assessment

## Overview

This repository contains my solution for the Business Intelligence and Machine Learning Technical Assessment for La Fabril.

The project demonstrates an end-to-end analytical workflow covering:

- Exploratory Data Analysis (EDA)
- Data quality assessment and ETL
- SQL-based business analysis
- Business Intelligence dashboard development
- Machine Learning modeling
- Natural-language SQL querying through a local AI agent
- Model persistence and reproducibility

The solution was designed to transform transactional retail sales data into a structured analytical environment that supports both traditional BI analysis and AI-assisted business querying.

---

## Project Architecture

The solution follows this workflow:

Source Retail Sales Data
        |
        v
EDA & Data Quality Assessment
        |
        v
ETL & Data Preparation
        |
        v
Analytical Dataset
        |
        +----------------------+
        |                      |
        v                      v
SQLite / SQL Analysis     Machine Learning
        |                 Random Forest
        |                      |
        v                      v
BI Dashboard              Persisted Model
Power BI                    Joblib
        |
        v
Local AI SQL Agent
Gemma 3 12B + SQLite Tool

---

## Repository Structure

prueba-tecnica-la-fabril/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── 01_EDA_Data_Preparation.ipynb
├── 02_SQL_Analysis.ipynb
├── 03_BI_Dashboard_La_Fabril_Diego_Arevalo.pbix
├── 04_Machine_Learning.ipynb
├── 05_AI_SQL_Agent.ipynb
│
├── sql_agent.py
├── random_forest_model.joblib
│
└── La_Fabril_BI_ML_Presentation_Diego_Arevalo.pptx

---

# 1. Exploratory Data Analysis and ETL

Notebook:

01_EDA_Data_Preparation.ipynb

The first stage focuses on understanding, validating, and preparing the source data.

The analysis includes:

- Dataset structure and dimensions
- Data types
- Missing values
- Duplicate records
- Primary key validation
- Referential integrity
- Date validation
- Numerical variable validation
- Negative sales analysis
- Material master validation
- Conversion factor validation
- Customer and material integration
- Data transformation
- Analytical variable creation
- Final data quality validation

### Key ETL Transformations

The analytical dataset was created by integrating:

- Sales transactions
- Customer master data
- Material master data

The process includes standardization of business identifiers and resolution of duplicated material IDs to prevent row multiplication during joins.

The qty_kilos variable was recalculated using the material-level conversion factor:

qty_kilos = qty_entregada × factor_kg

Negative venta_neta transactions were preserved rather than automatically removed, since they may represent legitimate business operations such as returns, credit notes, or commercial adjustments.

The resulting analytical dataset was used as the foundation for the subsequent SQL, BI, Machine Learning, and AI stages.

---

# 2. SQL Business Analysis

Notebook:

02_SQL_Analysis.ipynb

The analytical dataset is loaded into a local SQLite database to demonstrate SQL-based business analysis.

The SQL analysis includes:

- General commercial indicators
- Net sales
- Sales volume in kilograms
- Costs
- Margin
- Monthly sales evolution
- Monthly growth
- Brand performance
- Brand volume participation
- Top customers
- Top materials
- Profitability by brand
- Negative net sales analysis
- Customer-level commercial indicators

Window functions such as LAG() are used to calculate month-over-month sales growth.

The SQL results are also compared against the analytical dataset to validate consistency between the ETL and SQL stages.

---

# 3. Business Intelligence Dashboard

File:

03_BI_Dashboard_La_Fabril_Diego_Arevalo.pbix

The Power BI dashboard presents the main commercial indicators in an interactive business-oriented format.

The dashboard focuses on:

- Sales performance
- Sales volume
- Customer performance
- Brand performance
- Product/material performance
- Monthly trends
- Commercial KPIs
- Business-level comparisons

The dashboard was designed to provide an executive-level overview while allowing users to explore the underlying commercial dimensions.

---

# 4. Machine Learning

Notebook:

04_Machine_Learning.ipynb

The Machine Learning stage evaluates the possibility of predicting sales-related outcomes using the prepared analytical dataset.

The workflow includes:

- Feature preparation
- Data preprocessing
- Train/test split
- Random Forest regression
- Model evaluation
- Error analysis
- Diagnostic analysis
- Model persistence

The selected model is persisted using Joblib:

random_forest_model.joblib

The model evaluation includes standard regression metrics such as:

- MAE
- RMSE
- R²

The model is treated as an analytical prototype rather than a production forecasting system, particularly because the source dataset presents business-data characteristics that require further validation before operational deployment.

---

# 5. AI SQL Agent

Notebook:

05_AI_SQL_Agent.ipynb

Python implementation:

sql_agent.py

The final stage implements a natural-language SQL agent capable of answering business questions using the local SQLite database.

The architecture combines:

- Local LLM inference
- Gemma 3 12B
- Ollama
- LangChain
- SQLite
- A controlled SQL execution tool

The user can ask questions such as:

- Which brands generated the highest sales?
- What were the monthly net sales?
- Which customers had the highest sales?
- Which materials had the highest sales volume?

The agent translates the business question into SQL, executes the query against the SQLite database, interprets the result, and provides a business-oriented response in Spanish.

---

## SQL Safety

The SQL execution tool was intentionally restricted to read-only operations.

Only the following query types are allowed:

SELECT
WITH

Operations such as the following are explicitly blocked:

INSERT
UPDATE
DELETE
DROP
ALTER
CREATE
REPLACE
TRUNCATE

This prevents the language model from modifying the underlying database.

The agent also receives the database schema as part of its system context so that SQL queries are generated according to the available analytical fields.

---

# 6. Data Confidentiality

The original source dataset provided for the technical assessment is not included in this public repository.

The source material was provided for the purpose of completing the technical assessment and contains confidential business information. Therefore, the original source files and derived data files containing the underlying transactional records are intentionally excluded from the public repository.

The repository contains the analytical workflows, code, notebooks, model artifacts, dashboard, presentation, and documentation developed as part of the assessment.

If full reproducibility using the original source data is required, the data can be provided to La Fabril through the appropriate confidential channel, subject to the applicable authorization.

---

# 7. Reproducibility

To reproduce the analytical workflow, the required source dataset must be available locally.

The expected workflow is:

1. Place the authorized source dataset in the project directory.
2. Run the EDA and ETL notebook.
3. Generate the analytical dataset.
4. Run the SQL analysis notebook.
5. Generate the SQLite database.
6. Run the Machine Learning notebook.
7. Generate the persisted Random Forest model.
8. Open the Power BI dashboard.
9. Run the AI SQL Agent using the local SQLite database.

The project uses relative paths where possible to maintain portability across environments.

---

# 8. Technologies

The project uses the following technologies:

### Data Analysis

- Python
- Pandas
- NumPy
- Matplotlib

### SQL

- SQLite
- SQL
- Window Functions

### Business Intelligence

- Microsoft Power BI

### Machine Learning

- Scikit-learn
- Random Forest
- Joblib

### Artificial Intelligence

- Ollama
- Gemma 3 12B
- LangChain
- LangChain Ollama

### Development Environment

- Jupyter Notebook
- Python
- Git
- GitHub

---

# 9. Main Deliverables

The repository includes the following deliverables:

01_EDA_Data_Preparation.ipynb
Data exploration, quality assessment and ETL.

02_SQL_Analysis.ipynb
SQL-based commercial analysis.

03_BI_Dashboard_La_Fabril_Diego_Arevalo.pbix
Interactive Power BI dashboard.

04_Machine_Learning.ipynb
Machine Learning workflow and evaluation.

05_AI_SQL_Agent.ipynb
AI SQL Agent implementation and testing.

sql_agent.py
Standalone AI SQL Agent implementation.

random_forest_model.joblib
Persisted Random Forest model.

La_Fabril_BI_ML_Presentation_Diego_Arevalo.pptx
Technical assessment presentation.

requirements.txt
Python dependencies.

---

# 10. Conclusion

This project demonstrates an end-to-end approach to transforming retail sales data into a business analytics solution.

The workflow integrates:

Data Quality
    ↓
ETL
    ↓
SQL Analysis
    ↓
Business Intelligence
    ↓
Machine Learning
    ↓
Artificial Intelligence

The objective is not only to produce individual analytical outputs, but to demonstrate how data engineering, BI, Machine Learning, and AI can be combined into a coherent analytical workflow.

The solution also emphasizes data validation, reproducibility, SQL safety, and responsible handling of confidential business information.

---

## Author

Diego Arévalo

Business Intelligence | Data Analytics | Machine Learning

August 2026
