# 🔎 DataTrust AI – Intelligent Data Quality Auditor

An automated data quality auditing platform built with **Python, Streamlit, Pandas and NumPy**. DataTrust AI helps users inspect datasets, identify common quality issues, detect potential numerical outliers and generate downloadable audit reports.

## 🚀 Overview

DataTrust AI makes dataset quality analysis easier through an interactive dashboard. Upload a CSV or Excel file and automatically analyze its structure, completeness, duplicate records and numerical values.

The application also provides recommendations to help users investigate detected issues without silently modifying their original data.

## ✨ Key Features

- **CSV & Excel Upload:** Analyze your own datasets.
- **Dataset Profiling:** View rows, columns, data types and unique values.
- **Missing Value Detection:** Identify missing cells across columns.
- **Duplicate Detection:** Find repeated values and exact duplicate records.
- **Outlier Detection:** Identify potential numerical outliers using the Interquartile Range (IQR) method.
- **Quality Score:** View an indicative dataset quality score.
- **Interactive Dashboard:** Explore dataset statistics and quality insights.
- **Automated Recommendations:** Get suggestions for investigating detected issues.
- **Data Explorer:** Search and inspect dataset records.
- **Export Reports:** Download quality audit reports and duplicate-reviewed datasets.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and profiling |
| NumPy | Numerical operations |
| IQR Method | Statistical outlier detection |

## 📊 How It Works

1. Upload a CSV or Excel dataset.
2. The application profiles the dataset.
3. Missing values and duplicate records are identified.
4. Numerical columns are analyzed for potential outliers using the IQR method.
5. A quality score and automated summary are generated.
6. Review the detected issues and recommendations.
7. Export the audit report or duplicate-reviewed dataset.

## 💻 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/JayeshKapade/DataTrust-AI.git
```

### 2. Navigate to the project folder

```bash
cd DataTrust-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
DataTrust-AI/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🔍 Outlier Detection Method

DataTrust AI uses the Interquartile Range (IQR) method to identify potential numerical outliers.

- Q1 = 25th percentile
- Q3 = 75th percentile
- IQR = Q3 − Q1

Potential outliers are values outside:

```text
Lower Bound = Q1 - 1.5 × IQR
Upper Bound = Q3 + 1.5 × IQR
```

Detected outliers are highlighted for review and are not automatically deleted.

## ⚠️ Limitations

- The quality score is an indicative prototype metric, not an industry-standard certification.
- Outlier detection uses statistical rules and may flag legitimate values.
- Repeated values are not necessarily errors.
- The generated quality summary is rule-based and does not use an external LLM.
- The application does not automatically modify missing values or remove outliers.
- Business-specific validation rules may be required for production datasets.

## 🎯 Project Objective

The objective of DataTrust AI is to demonstrate how Python-based data profiling and statistical techniques can be combined with an interactive dashboard to simplify data quality auditing.

## 👨‍💻 Author

**Jayesh Kapade**

GitHub: [@JayeshKapade](https://github.com/JayeshKapade)

---

*DataTrust AI – Making Data Quality Analysis Simpler and Smarter.*
