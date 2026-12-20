<div align="center">

# 🚚 Logistics Intelligence

### AI-Assisted Logistics Data Analytics & Decision Support Platform

<p>
  Transforming raw logistics data into meaningful insights through
  data analytics, interactive visualisation, and AI-assisted intelligence.
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" />
</p>

<p>
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
</p>

</div>

---

## 📌 About the Project

Logistics Intelligence is a Python-based data analytics and decision-support platform designed to simplify logistics data exploration, automate dataset profiling, and support data-driven decision-making.

The platform combines Python, data analytics, interactive visualisation, MySQL database connectivity, and AI-assisted natural-language query processing to transform raw datasets into meaningful insights.

---

## 1. Project Overview

Logistics Intelligence provides an interactive environment for analysing structured datasets without requiring users to manually perform every analytical operation.

Users can upload datasets, connect to MySQL databases, examine data quality, explore numerical and categorical variables, filter records, and interact with their data through an AI-assisted query interface.

### Key Highlights

- CSV and Excel dataset upload.
- MySQL database integration.
- Automated dataset profiling.
- Missing-value and duplicate analysis.
- Numerical and categorical analysis.
- Interactive data visualisation.
- Dataset exploration and record filtering.
- AI-assisted natural-language queries.
- Analytical insights and data export capabilities.

---

## 2. Dashboard Preview

### 2.1 Dashboard Overview

The main dashboard provides an overview of the loaded dataset and important analytical information.

![Dashboard Overview](Logistics_Intelligence/assets/screenshots/dashboard-overview.png.png)

### 2.2 AI-Powered Query Assistant

The AI-assisted query interface interprets natural-language questions and helps users perform analytical operations on their datasets.

![AI Query Assistant](Logistics_Intelligence/assets/screenshots/ai-query-assistant.png.png)

### 2.3 Ask Your Data

An interactive interface that allows users to submit questions and explore information from their datasets.

![Ask Your Data](Logistics_Intelligence/assets/screenshots/ask-your-data.png.png)

---

## 3. Core Features

### 3.1 Automated Dataset Profiling

Examines dataset structure and provides information about:

- Number of rows and columns.
- Column names and data types.
- Missing values.
- Duplicate records.
- Statistical summaries.

![Missing Values Analysis](Logistics_Intelligence/assets/screenshots/missing-values.png.png)

### 3.2 Numerical Analysis

Provides statistical analysis and visualisation of numerical variables to identify distributions, patterns, and relationships.

![Numerical Analysis](Logistics_Intelligence/assets/screenshots/numerical-analysis.png.png)

### 3.3 Correlation Analysis

Identifies relationships between numerical variables through a correlation matrix.

![Correlation Matrix](Logistics_Intelligence/assets/screenshots/correlation-matrix.png.png)

### 3.4 Categorical Analysis

Explores categorical variables and their distributions to identify patterns across different categories.

![Category Analysis](Logistics_Intelligence/assets/screenshots/category-analysis.png.png)

### 3.5 Data Explorer

Provides an interface to inspect and explore records from uploaded datasets.

![Data Explorer](Logistics_Intelligence/assets/screenshots/data-explorer.png.png)

### 3.6 Record Filtering

Allows users to filter dataset records and examine specific subsets of information.

![Filter Records](Logistics_Intelligence/assets/screenshots/filter-records.png.png)

### 3.7 MySQL Database Integration

Supports connecting to a MySQL database to retrieve structured data for further analysis.

![MySQL Connection](Logistics_Intelligence/assets/screenshots/mysql-connection.png.png)

---

## 4. Problem Statement

Logistics operations generate large volumes of structured data, including vehicle records, inventory information, transportation details, and operational transactions.

Extracting meaningful insights from these datasets can require programming knowledge, manual analysis, and considerable time.

Logistics Intelligence aims to address this challenge by providing an interactive platform that simplifies data exploration, automates common analytical tasks, and supports informed decision-making.

---

## 5. Project Objectives

- Simplify logistics data analysis.
- Automate dataset profiling and validation.
- Provide interactive data visualisation.
- Enable natural-language interaction with datasets.
- Integrate structured data through MySQL.
- Support data-driven decision-making.
- Reduce manual effort in routine analytical tasks.

---

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computation |
| Streamlit | Interactive web application |
| Plotly | Interactive visualisations |
| MySQL | Relational database |
| MySQL Connector | Database connectivity |
| OpenPyXL | Excel file handling |
| Google Gemini API | AI-assisted query interpretation |
| Git | Version control |
| GitHub | Source code hosting |

---

## 7. System Architecture

The application follows a modular architecture in which individual components handle data loading, profiling, analysis, database connectivity, and query processing.

```text
                      USER
                        |
                        v
               STREAMLIT DASHBOARD
                        |
               +--------+--------+
               |                 |
               v                 v
           FILE UPLOAD       MYSQL DATABASE
           CSV / EXCEL       CONNECTION
               |                 |
               +--------+--------+
                        |
                        v
                   DATA LOADER
                        |
                        v
                 DATA VALIDATION
                        |
                        v
                 DATASET PROFILER
                        |
                +-------+-------+
                |               |
                v               v
           DATA ANALYSIS    QUERY ENGINE
                |               |
                v               v
          VISUALISATIONS   AI INTERPRETATION
                |               |
                +-------+-------+
                        |
                        v
                INSIGHTS & RESULTS
```

---

## 8. Project Structure

```text
logistic_intelligence/
│
├── README.md
│
└── Logistics_Intelligence/
    │
    ├── app.py
    ├── analysis.py
    ├── data_loader.py
    ├── dataset_profiler.py
    ├── db_connection.py
    ├── db_connection_backup.py
    ├── query_engine.py
    ├── logistics_sample_100.csv
    ├── requirements.txt
    ├── run_dashboard.bat
    ├── .env
    ├── .gitignore
    │
    └── assets/
        └── screenshots/
            ├── dashboard-overview.png.png
            ├── numerical-analysis.png.png
            ├── correlation-matrix.png.png
            ├── category-analysis.png.png
            ├── missing-values.png.png
            ├── ask-your-data.png.png
            ├── data-explorer.png.png
            ├── mysql-connection.png.png
            ├── ai-query-assistant.png.png
            └── filter-records.png.png
```

---

## 9. Dataset Description

The project includes a sample logistics dataset named `logistics_sample_100.csv`.

The sample dataset contains:

- 100 records.
- 13 columns.

It can be used to explore the application's data-loading, profiling, filtering, and analytical capabilities.

Users can also upload their own compatible CSV or Excel datasets.

---

## 10. Installation and Setup

### Prerequisites

Make sure the following are installed:

- Python
- Git
- Visual Studio Code (recommended)
- MySQL Server (for database integration)

### Step 1: Clone the Repository

```bash
git clone https://github.com/ANSHUKUMARI10/logistic_intelligence.git
```

### Step 2: Navigate to the Application Directory

```bash
cd logistic_intelligence/Logistics_Intelligence
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 11. Environment Configuration

Some integrations require API credentials and database configuration.

Create a `.env` file in the application directory and configure the required environment variables.

Example:

```env
GEMINI_API_KEY=your_gemini_api_key

DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name
```

Use the exact variable names expected by your application code.

**Security note:** Never upload API keys, database passwords, or other credentials to GitHub. Keep `.env` excluded through `.gitignore`.

---

## 12. Running the Application

Activate the virtual environment and execute:

```bash
streamlit run app.py
```

Alternatively, on Windows, use the provided batch file if configured:

```bash
run_dashboard.bat
```

The Streamlit application will open in your default browser.

---

## 13. Dashboard Modules

The application is organised into the following modules:

| Module | Description |
|---|---|
| Overview | Displays a general summary of the dataset |
| Ask Your Data | Natural-language interaction with the dataset |
| Data Profile | Examines dataset structure and quality |
| Numerical Analysis | Statistical analysis of numerical variables |
| Category Analysis | Analysis of categorical variables |
| Explore & Export | Data exploration, filtering, and available export operations |

---

## 14. AI-Assisted Query Processing

The AI-assisted query workflow is designed to make dataset analysis more accessible.

The general process is:

1. The user submits a natural-language question.
2. The AI component interprets the question.
3. The query engine prepares an analytical operation.
4. The operation is executed against the loaded dataset.
5. The application presents the resulting output.

The objective is to separate AI-assisted interpretation from actual data computation. Analytical results should be calculated using the underlying dataset rather than generated or guessed by the AI.

---

## 15. Data Processing Workflow

The application follows a structured data-processing workflow:

1. Dataset input through file upload or database connection.
2. Data loading and validation.
3. Dataset profiling.
4. Numerical and categorical analysis.
5. Interactive visualisation.
6. Natural-language query processing.
7. Presentation of analytical results.

---

## 16. Database Integration

The MySQL integration module provides database connectivity for retrieving structured information.

Database credentials should be configured securely through environment variables.

The database connection module is responsible for establishing connections and retrieving data for further analysis.

---

## 17. Data Validation and Error Handling

The data-loading and profiling components are designed to handle common data-quality issues, including:

- Empty datasets.
- Missing or invalid column information.
- Duplicate records.
- Column-name inconsistencies.
- Unsupported file formats.
- Database connection errors.

---

## 18. Current Limitations

The project is under active development. Some limitations include:

- Natural-language query interpretation may not correctly understand every question.
- AI API availability and response limits can affect query processing.
- Query support depends on implemented operations and dataset structure.
- Database integration requires valid connection credentials.
- Analytical results depend on the quality and consistency of input data.

---

## 19. Future Enhancements

Potential improvements include:

- More reliable natural-language query interpretation.
- Advanced logistics performance indicators.
- Predictive analytics for transportation and inventory.
- Anomaly detection in logistics operations.
- Automated analytical report generation.
- Enhanced database support.
- Improved query validation and error handling.
- Role-based access and user authentication.

---

## 20. Learning Outcomes

Developing this project provided practical experience in:

- Python programming.
- Data manipulation using Pandas and NumPy.
- Exploratory Data Analysis (EDA).
- Interactive dashboard development using Streamlit.
- Data visualisation using Plotly.
- MySQL database connectivity.
- AI-assisted application development.
- Modular software development.
- Version control using Git and GitHub.

---

## 21. Contributing

Suggestions, improvements, and contributions are welcome.

To contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Submit a pull request.

---

## 22. Author

**Anshu Kumari**

B.Sc. Electronics (Honours) | University of Delhi

Interested in Python, data analytics, database management, AI-assisted applications, and technology-driven problem solving.

GitHub: [ANSHUKUMARI10](https://github.com/ANSHUKUMARI10)

---

## 23. License

This project is currently available for educational and portfolio purposes. A formal open-source licence can be added separately if required.

---

**Logistics Intelligence — Turning Logistics Data into Actionable Insights.**
