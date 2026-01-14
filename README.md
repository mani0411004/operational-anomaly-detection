# Operational Anomaly & Inefficiency Detection System

## 📌 Problem Statement
In large organizations, operational inefficiencies (e.g., delays, waste) and anomalies (e.g., fraud, errors) often go undetected due to the sheer volume of data. Manual checks are slow, reactive, and prone to human error.

## 🚀 Solution Overview
This project is an **Enterprise-Grade Data Analytics System** that automates the detection of these issues. It uses a **Hybrid Approach** combining:
1.  **Configurable Business Rules:** To catch known violations based on department-specific thresholds.
2.  **Machine Learning (Isolation Forest):** To detect hidden, unknown patterns that rules might miss.
3.  **Traceability Engine:** Explains *why* a record was flagged (Rule Violation vs. ML Pattern).

## 🛠️ Tech Stack
-   **Language:** Python 3.x
-   **Core:** Pandas, NumPy, Scikit-Learn
-   **Logging:** Python Logging Module (Audit Trails)
-   **Configuration:** Externalized Config (config.py)

## 📂 Project Structure
```
├── data/                   # Input and output data files
├── docs/                   # Documentation (Design, Interview Prep)
├── reports/                # Generated Insights
│   ├── detailed_anomalies.csv  # For Analysts
│   ├── management_insights.txt # For Managers
│   └── system.log              # Execution Logs
├── src/                    # Source code
│   ├── config.py           # Centralized Rules & Thresholds
│   ├── data_generator.py   # Generates realistic test data
│   └── main.py             # Core logic (ETL, ML, Reporting)
└── README.md               # Project overview
```

## ⚙️ Enterprise Features
1.  **Externalized Configuration:** All business rules (min/max values) are in `src/config.py`, allowing changes without touching code.
2.  **Hybrid Risk Scoring:** Combines Rule Score (60%) and ML Score (40%) for a balanced assessment.
3.  **Audit Logging:** Tracks every step of the execution in `system.log` for debugging and compliance.
4.  **Actionable Reporting:** Generates a "Management Insights" text file summarizing high-risk areas.

## 🏃‍♂️ How to Run
1.  **Install Dependencies:**
    ```bash
    pip install pandas numpy scikit-learn matplotlib
    ```
2.  **Generate Data:**
    ```bash
    python src/data_generator.py
    ```
3.  **Run Analysis:**
    ```bash
    python src/main.py
    ```
4.  **Check Reports:** Open `reports/management_insights.txt` for the summary.
