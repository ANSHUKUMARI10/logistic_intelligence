
# Logistics Intelligence
### AI-Assisted Logistics Data Analytics & Decision Support Platform

![Python](https://img.shields.io/badge/Python-3.15-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75)
![Status](https://img.shields.io/badge/Project-In%20Development-orange)

**Logistics Intelligence** is a Python-based data analytics and decision-support platform designed to simplify dataset exploration, automate data profiling, generate visual insights, and support natural-language interaction with structured data.

The platform allows users to upload CSV or Excel datasets, connect to a MySQL database, explore data characteristics, perform statistical analysis, and ask questions about their data through an interactive dashboard.

---

# Table of Contents

1. [Project Overview](#1-project-overview)
2. [Problem Statement](#2-problem-statement)
3. [Project Objectives](#3-project-objectives)
4. [Key Features](#4-key-features)
5. [Dashboard Preview](#5-dashboard-preview)
6. [Technology Stack](#6-technology-stack)
7. [System Architecture](#7-system-architecture)
8. [Project Structure](#8-project-structure)
9. [Dataset Description](#9-dataset-description)
10. [Installation and Setup](#10-installation-and-setup)
11. [Environment Configuration](#11-environment-configuration)
12. [Running the Application](#12-running-the-application)
13. [Dashboard Modules](#13-dashboard-modules)
14. [Natural Language Query Engine](#14-natural-language-query-engine)
15. [Data Processing Workflow](#15-data-processing-workflow)
16. [Database Integration](#16-database-integration)
17. [Data Validation and Error Handling](#17-data-validation-and-error-handling)
18. [Current Limitations](#18-current-limitations)
19. [Future Enhancements](#19-future-enhancements)
20. [Learning Outcomes](#20-learning-outcomes)
21. [Contributing](#21-contributing)
22. [Author](#22-author)
23. [License](#23-license)

---

# 1. Project Overview

Logistics Intelligence aims to make data analysis more accessible by combining Python-based data processing, automated profiling, interactive visualizations, and AI-assisted query interpretation.

Traditional data analysis often requires users to write SQL queries or Python code to understand a dataset. This platform aims to reduce that effort through an interactive interface.

Users can upload their own datasets and explore information without manually writing analysis scripts.

The project follows a modular architecture, separating data loading, profiling, analysis, database connectivity, and query execution.

### Core Workflow

1. Upload a CSV or Excel dataset.
2. Load and validate the dataset.
3. Generate an automatic data profile.
4. Explore numerical and categorical variables.
5. Visualize patterns and relationships.
6. Ask questions about the loaded dataset.
7. Execute supported analytical operations.
8. View and export analytical results.

# 2. Problem Statement

Working with structured datasets can be challenging for users who do not have advanced programming or database knowledge.

Common difficulties include:

- Understanding unfamiliar datasets.
- Identifying missing and duplicate values.
- Recognizing numerical and categorical variables.
- Calculating descriptive statistics.
- Identifying patterns and relationships.
- Generating visualizations.
- Writing queries to retrieve specific information.

Logistics Intelligence addresses these challenges by providing a unified interface for dataset exploration and analytical operations.

# 3. Project Objectives

The primary objectives are:

- Develop a reusable data-loading system.
- Support CSV and Excel file formats.
- Enable MySQL database connectivity.
- Automate dataset profiling.
- Identify missing values and duplicate records.
- Perform numerical and categorical analysis.
- Generate interactive visualizations.
- Develop a natural-language query interface.
- Execute supported operations using actual dataset values.
- Build a modular and extensible analytics platform.

# 4. Key Features

### 4.1 Multiple Data Sources
- Upload CSV files.
- Upload Excel files.
- Connect to MySQL databases.

### 4.2 Automated Dataset Profiling
- Dataset dimensions.
- Column information.
- Data types.
- Missing-value analysis.
- Duplicate-row detection.
- Numerical and categorical column identification.

### 4.3 Numerical Analysis
- Descriptive statistics.
- Mean, median, standard deviation.
- Minimum and maximum values.
- Distribution analysis.
- Outlier visualization.
- Correlation analysis.

### 4.4 Categorical Analysis
- Category distribution.
- Frequency analysis.
- Group-wise comparisons.
- Categorical visualizations.

### 4.5 AI-Assisted Data Queries
- Natural-language question input.
- Query interpretation.
- Structured analytical operations.
- Dataset-based result generation.

### 4.6 Interactive Dashboard
- Streamlit-based interface.
- Multiple analytical sections.
- Interactive Plotly visualizations.
- Data exploration and export functionality.

# 5. Dashboard Preview

The following screenshots demonstrate the current dashboard interface and its analytical capabilities.

<!-- IMAGE 1: Save the main dashboard screenshot as dashboard-overview.png -->
### 5.1 Dashboard Overview

![Image 1 - Dashboard Overview](assets/screenshots/dashboard-overview.png)

<!-- IMAGE 2: Save the numerical analysis screenshot as numerical-analysis.png -->
### 5.2 Numerical Analysis

![Image 2 - Numerical Analysis](assets/screenshots/numerical-analysis.png)

<!-- IMAGE 3: Save the correlation matrix screenshot as correlation-matrix.png -->
### 5.3 Correlation Matrix

![Image 3 - Correlation Matrix](assets/screenshots/correlation-matrix.png)

<!-- IMAGE 4: Save the category analysis screenshot as category-analysis.png -->
### 5.4 Category Analysis

![Image 4 - Category Analysis](assets/screenshots/category-analysis.png)

<!-- IMAGE 5: Save the missing values screenshot as missing-values.png -->
### 5.5 Missing Value Analysis

![Image 5 - Missing Values](assets/screenshots/missing-values.png)

# 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive web application |
| Plotly | Interactive data visualization |
| MySQL | Relational database |
| mysql-connector-python | MySQL connectivity |
| Google Gemini API | AI-assisted query interpretation |
| OpenPyXL | Excel file handling |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control and project hosting |
| VS Code | Development environment |

# 7. System Architecture

The platform follows a modular data-processing architecture.

```text
                 USER
                  |
                  v
          STREAMLIT INTERFACE
                  |
                  v
            DATA SOURCE
           /            \
          v              v
      CSV / EXCEL       MYSQL
          |              |
          v              v
       DATA LOADING LAYER
                  |
                  v
          DATA VALIDATION
                  |
                  v
        DATA PROFILING ENGINE
                  |
                  v
          ANALYTICS ENGINE
          /             \
         v               v
   NUMERICAL          CATEGORICAL
    ANALYSIS            ANALYSIS
         \               /
          v             v
        VISUALIZATION LAYER
                  |
                  v
         NATURAL LANGUAGE
            QUERY ENGINE
                  |
                  v
         QUERY EXECUTION
                  |
                  v
          RESULTS DISPLAY
```

The architecture separates data ingestion, processing, analytics, and presentation to improve maintainability and support future enhancements.

# 8. Project Structure

```text
Logistics_Intelligence/
│
├── assets/
│   └── screenshots/
│       ├── dashboard-overview.png
│       ├── numerical-analysis.png
│       ├── correlation-matrix.png
│       ├── category-analysis.png
│       └── missing-values.png
│
├── app.py
├── analysis.py
├── data_loader.py
├── dataset_profiler.py
├── db_connection.py
├── db_connection_backup.py
├── query_engine.py
│
├── logistics_sample_100.csv
├── requirements.txt
├── run_dashboard.bat
├── .env
├── .gitignore
└── README.md
```

### Main Python Modules

| File | Responsibility |
|---|---|
| `app.py` | Main Streamlit application and dashboard interface |
| `data_loader.py` | Loads and validates CSV and Excel files |
| `dataset_profiler.py` | Profiles dataset structure and quality |
| `analysis.py` | Performs statistical analysis and visualizations |
| `db_connection.py` | Handles MySQL database connectivity |
| `query_engine.py` | Interprets and executes supported data queries |

# 9. Dataset Description

The project includes a sample logistics dataset:

`logistics_sample_100.csv`

The sample dataset contains 100 records and 13 columns.

It represents logistics and fleet-operation information.

### Example Dataset Attributes

| Column | Description |
|---|---|
| Record_ID | Unique record identifier |
| Transaction_Date | Date of logistics transaction |
| Unit | Associated operational unit |
| Base_Location | Location of the operational base |
| Vehicle_ID | Vehicle identifier |
| Vehicle_Type | Category of vehicle |
| Mission_Type | Type of assigned mission |
| Operational_Status | Current operational status |
| Distance_KM | Distance travelled in kilometres |
| Fuel_Used_Litres | Fuel consumption |
| Maintenance_Cost_INR | Maintenance expenditure |
| Spare_Parts_Used | Number of spare parts used |
| Delivery_Delay_Hours | Recorded delivery delay |

The sample dataset is intended for demonstrating the platform's analytical functionality. Users can also upload their own compatible datasets.

# 10. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/ANSHUKUMARI10/logistic_intelligence.git
```

### Step 2: Navigate to the Project Directory

```bash
cd logistic_intelligence
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

# 11. Environment Configuration

Some features require external database or AI service credentials.

Create a `.env` file in the project root directory.

Example configuration:

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name

GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_model_name
```

Replace the example values with your own credentials.

**Security note:**
- Never commit your `.env` file.
- Do not publish API keys or database passwords.
- Keep sensitive configuration outside the source code.
- Use `.gitignore` to exclude confidential files.

# 12. Running the Application

After installing the dependencies and configuring the environment, start the Streamlit application:

```bash
streamlit run app.py
```

The application will start locally and provide a browser link, usually:

```text
http://localhost:8501
```

Open the link in your browser to access the dashboard.

For Windows users, the project also includes:

```text
run_dashboard.bat
```

This batch file can be used as a convenient application launcher if configured correctly.

# 13. Dashboard Modules

The application currently provides several analytical sections.

### 13.1 Overview

Displays general information about the loaded dataset, including:

- Total records.
- Total columns.
- Missing cells.
- Duplicate rows.

### 13.2 Ask Your Data

Provides an interface where users can enter natural-language questions about their dataset.

The query engine interprets supported questions and performs corresponding analytical operations.

### 13.3 Data Profile

Provides information about:

- Column names.
- Data types.
- Missing values.
- Numerical and categorical variables.
- Dataset characteristics.

### 13.4 Numerical Analysis

Provides statistical summaries and visual analysis of numerical variables.

Examples include:

- Descriptive statistics.
- Distribution charts.
- Box plots.
- Outlier exploration.
- Correlation matrix.

### 13.5 Category Analysis

Allows users to explore categorical variables and examine their frequency distributions.

Examples include:

- Vehicle type distribution.
- Operational status distribution.
- Base location distribution.
- Group-wise comparisons.

### 13.6 Explore and Export

Provides functionality to explore records, apply available filters, and export analytical data where supported.

# 14. Natural Language Query Engine

One of the major objectives of Logistics Intelligence is to enable users to interact with structured datasets using natural language.

Instead of writing every analytical operation manually, users can ask questions such as:

- How many records are present in the dataset?
- What is the average distance travelled?
- Which vehicle type appears most frequently?
- Show records where delivery delay is greater than 10 hours.
- What is the highest maintenance cost?

### Query Processing Workflow

```text
USER QUESTION
      |
      v
QUERY INTERPRETATION
      |
      v
STRUCTURED QUERY PLAN
      |
      v
QUERY VALIDATION
      |
      v
PANDAS EXECUTION
      |
      v
RESULT VALIDATION
      |
      v
DISPLAY RESULT
```

The intended architecture separates AI-assisted interpretation from actual data computation.

The AI component is used to help interpret user questions. Supported operations are executed against the loaded dataset using Python and Pandas.

This separation is important because analytical results should come from the actual data rather than generated assumptions.

**Note:** Natural-language query support is still under development. Not every question or analytical request is currently supported.

# 15. Data Processing Workflow

The application follows a structured data-processing workflow.

### Data Loading
The data loader reads supported file formats and creates a Pandas DataFrame.

### Data Validation
The application checks basic dataset conditions, including file format, empty data, and column-name issues.

### Data Profiling
The profiler examines dataset dimensions, data types, missing values, and column characteristics.

### Data Analysis
The analytics module performs numerical and categorical analysis.

### Visualization
Plotly is used to generate interactive charts for exploring data patterns.

### Query Execution
Supported query operations are validated and executed against the loaded dataset.

# 16. Database Integration

The platform includes MySQL connectivity as an additional data-source option.

Database integration allows users to work with structured information stored in relational databases rather than relying only on uploaded files.

The database connection configuration is managed separately from the dashboard logic.

Database credentials should be provided through environment variables and must not be hardcoded into publicly shared files.

# 17. Data Validation and Error Handling

Data validation is an important part of a reliable analytics platform.

The project includes checks for several common input problems.

Examples include:

- Unsupported file formats.
- Missing files.
- Empty datasets.
- Invalid CSV files.
- Duplicate column names.
- Blank column names.
- Missing values.
- Invalid query columns.
- Unsupported query operations.

The objective is to identify invalid inputs early and provide understandable error messages rather than silently generating incorrect results.

# 18. Current Limitations

Logistics Intelligence is an actively developing project.

Some current limitations include:

- Natural-language query interpretation is not yet comprehensive.
- Complex multi-condition questions may require additional query support.
- AI service availability depends on external API access.
- Automatic data-type detection may require manual review for unusual datasets.
- Large datasets require further performance testing.
- MySQL integration requires valid database credentials and a compatible schema.
- Not every dataset-specific analytical question is supported.

The project is not yet intended to replace a production-grade business intelligence platform.

# 19. Future Enhancements

Planned improvements include:

- More robust natural-language query understanding.
- Better handling of ambiguous user questions.
- Expanded analytical operations.
- Automatic date and time-series analysis.
- Advanced outlier detection.
- Improved data-cleaning recommendations.
- Additional database integrations.
- Larger dataset performance optimization.
- User authentication and access control.
- Downloadable analytical reports.
- Automated insight generation.
- Deployment to a cloud platform.

# 20. Learning Outcomes

Developing this project provides practical experience in:

- Python programming.
- Pandas-based data analysis.
- Data preprocessing and validation.
- Statistical analysis.
- Data visualization.
- SQL and relational databases.
- API integration.
- Natural-language processing concepts.
- Streamlit application development.
- Modular software architecture.
- Git and GitHub version control.

# 21. Contributing

Suggestions, bug reports, and contributions are welcome.

To contribute:

1. Fork the repository.
2. Create a new feature branch.
3. Make your changes.
4. Test the functionality.
5. Submit a pull request.

For major changes, open an issue first to discuss the proposed improvement.

# 22. Author

**Anshu Kumari**

B.Sc. Electronics (Honours)  
University of Delhi

Interested in Python development, data analytics, database management, and AI-assisted applications.

GitHub: [ANSHUKUMARI10](https://github.com/ANSHUKUMARI10)

Project Repository: [Logistics Intelligence](https://github.com/ANSHUKUMARI10/logistic_intelligence)

# 23. License

This project is currently a personal development and learning project.

A formal open-source license can be added to the repository when one is selected.
