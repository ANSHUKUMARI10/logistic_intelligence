# Logistics Intelligence
### AI-Assisted Logistics Data Analytics & Decision Support Platform

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458)
![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B)
![Plotly](https://img.shields.io/badge/Visualisation-Plotly-3F4F75)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

Logistics Intelligence is a Python-based data analytics and decision-support platform designed to simplify the exploration and analysis of structured operational datasets.

The application integrates automated dataset profiling, exploratory data analysis, interactive visualisation, data filtering, and natural-language query processing into a unified dashboard.

Initially developed around logistics data, the project aims to evolve into a reusable analytics platform capable of working with different structured datasets.

> **Project Status:** Active Development. Core dashboard and data-exploration functionalities are implemented. Natural-language query interpretation and execution are being improved.

---

# Table of Contents

1. [Project Overview](#1-project-overview)
2. [Problem Statement](#2-problem-statement)
3. [Project Objectives](#3-project-objectives)
4. [Key Features](#4-key-features)
5. [Technology Stack](#5-technology-stack)
6. [System Architecture](#6-system-architecture)
7. [Project Structure](#7-project-structure)
8. [Dataset Description](#8-dataset-description)
9. [Installation and Setup](#9-installation-and-setup)
10. [Environment Configuration](#10-environment-configuration)
11. [Running the Application](#11-running-the-application)
12. [Dashboard Workflow](#12-dashboard-workflow)
13. [Natural-Language Query Engine](#13-natural-language-query-engine)
14. [Data Processing and Validation](#14-data-processing-and-validation)
15. [Security and Privacy](#15-security-and-privacy)
16. [Current Limitations](#16-current-limitations)
17. [Future Enhancements](#17-future-enhancements)
18. [Learning Outcomes](#18-learning-outcomes)
19. [Disclaimer](#19-disclaimer)

---

# 1. Project Overview

Modern logistics operations generate large volumes of structured data related to vehicle utilisation, mission assignments, fuel consumption, maintenance expenditure, spare-parts usage, operational readiness, and delivery performance.

Extracting meaningful insights from such datasets often requires repetitive data cleaning, transformation, aggregation, and visualisation.

Logistics Intelligence addresses this challenge by providing an integrated analytical environment where users can upload datasets, automatically inspect their structure, perform exploratory analysis, and investigate operational patterns.

The platform follows a data-driven approach in which analytical calculations are performed using Python and Pandas.

The initial demonstration uses a logistics dataset containing 100 records and 13 attributes.

# 2. Problem Statement

Traditional spreadsheet-based analysis can become inefficient when working with datasets containing multiple numerical, categorical, and date-related attributes.

Users frequently need to:
- Identify missing and duplicate records.
- Understand the structure of unfamiliar datasets.
- Calculate descriptive statistics.
- Compare different operational categories.
- Identify patterns and anomalies.
- Generate visual summaries.
- Extract relevant records using filters.

Performing these activities manually increases repetitive work and makes analysis less scalable.

Logistics Intelligence aims to automate these workflows through dataset profiling, reusable analytical functions, and an interactive dashboard.

# 3. Project Objectives

The primary objectives are:

- Develop a reusable data ingestion pipeline for CSV and Excel datasets.
- Integrate MySQL database connectivity.
- Automate dataset profiling and data-quality inspection.
- Perform numerical and categorical exploratory data analysis.
- Generate interactive data visualisations.
- Enable dynamic filtering and data export.
- Develop a natural-language interface for querying datasets.
- Execute analytical operations using actual dataset values.
- Build a modular and extensible analytics architecture.

# 4. Key Features

## 📸 Dashboard Preview

Logistics Intelligence provides an interactive dashboard for exploring datasets, analysing numerical and categorical variables, identifying missing values, and examining relationships between variables.

### Dashboard Overview
![Dashboard Overview](assets/screenshots/dashboard-overview.webp)

### Numerical Analysis
Explore descriptive statistics, distributions, and outliers.
![Numerical Analysis](assets/screenshots/numerical-analysis.webp)

### Correlation Matrix
Examine relationships between numerical variables.
![Correlation Matrix](assets/screenshots/correlation-matrix.webp)

### Category Analysis
Explore categorical distributions and compare groups.
![Category Analysis](assets/screenshots/category-analysis.webp)

### Missing Value Analysis
Identify missing values across dataset columns.
![Missing Value Analysis](assets/screenshots/missing-values.webp)


## 4.1 Data Ingestion

Supports loading structured data from:

- CSV files.
- Excel workbooks.
- MySQL databases.

Data is loaded into Pandas DataFrames for subsequent processing.

## 4.2 Automated Dataset Profiling

The profiling module examines the structure and quality of an uploaded dataset.

Key capabilities include:

- Dataset dimensions.
- Column identification.
- Data-type detection.
- Missing-value analysis.
- Duplicate-record detection.
- Numerical and numeric-text column identification.
- Categorical column identification.
- Date-like column detection.

## 4.3 Exploratory Data Analysis

The analytics layer provides operations such as:

- Descriptive statistical analysis.
- Numerical summaries.
- Category-wise aggregation.
- Group-based comparisons.
- Distribution analysis.
- Correlation and relationship exploration.
- Interactive chart generation.

## 4.4 Interactive Visualisation

The dashboard uses Plotly to present analytical results through interactive visualisations.

Users can explore patterns, compare categories, and examine numerical distributions.

## 4.5 Data Filtering and Export

Users can:

- Preview uploaded records.
- Filter datasets using selected columns.
- Inspect filtered results.
- Export filtered records for further analysis.

## 4.6 Natural-Language Data Queries

The project includes an evolving query-engine module that aims to let users interact with datasets using everyday language.

For example:

- How many records are present?
- Which vehicle type appears most frequently?
- What is the average fuel consumption?
- Which unit has the highest maintenance expenditure?

The query engine is designed to interpret supported questions, generate structured query plans, validate requested operations, and execute calculations using Pandas.

This functionality is still under development and does not yet support every possible question.



# 5. Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Pandas | Data manipulation and analytical processing |
| Streamlit | Interactive dashboard development |
| Plotly | Data visualisation |
| MySQL | Relational database management |
| MySQL Connector/Python | Database connectivity |
| python-dotenv | Environment-variable management |
| OpenPyXL | Excel file processing |
| Git | Version control |
| GitHub | Source-code management |

# 6. System Architecture

The application follows a modular architecture consisting of data ingestion, profiling, analytics, query processing, and presentation layers.

```text
                 DATA SOURCES
             CSV / EXCEL / MYSQL
                      |
                      v
                DATA LOADING
                 data_loader.py
                      |
                      v
              PANDAS DATAFRAME
                      |
          +-----------+------------+
          |                        |
          v                        v
    DATA PROFILING           QUERY INTERFACE
 dataset_profiler.py              |
          |                        v
          v                 QUERY INTERPRETATION
   DATA CHARACTERISTICS           |
          |                        v
          |                 STRUCTURED QUERY PLAN
          |                        |
          |                        v
          |                  PLAN VALIDATION
          |                        |
          v                        v
    ANALYTICS ENGINE       QUERY EXECUTION ENGINE
     analysis.py             query_engine.py
          |                        |
          +------------+-----------+
                       |
                       v
               STREAMLIT DASHBOARD
                     app.py
                       |
                       v
              TABLES / CHARTS /
              FILTERED RESULTS
