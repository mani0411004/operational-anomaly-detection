# User Manual: How to Run the Project

This guide explains how to set up and run the **Operational Anomaly & Inefficiency Detection System** (Enterprise Edition) on your local Windows machine.

## 1. Prerequisites
*   **Python Installed**: You need Python installed. You can check by typing `py --version` in your terminal.
*   **VS Code (Optional)**: Recommended for viewing code and Markdown files.

## 2. Open the Terminal
1.  Open the folder `Operational Anomaly & Inefficiency Detection System` in VS Code or File Explorer.
2.  If in File Explorer, type `cmd` in the address bar and hit Enter to open a Command Prompt in this folder.
3.  If in VS Code, open the terminal (`Ctrl + ~`).

## 3. Install Required Libraries
Copy and paste this command into your terminal to install the necessary tools:

```bash
py -m pip install pandas numpy scikit-learn matplotlib
```

## 4. Step 1: Generate the Data
We need to create the synthetic data first. Run this command:

```bash
py src/data_generator.py
```

*   **What this does**: Generates 500 operational records based on the rules defined in `src/config.py`.
*   **Expected Output**:
    ```text
    Generating synthetic data using Enterprise Config...
    Data generated successfully! Saved to .../data/operational_data.csv
    Total Rows: 500
    ```

## 5. Step 2: Run the Analysis (Interactive Mode)
Now, run the main system. It will ask you for input!

```bash
py src/main.py
```

**Follow the Prompts:**
1.  **Department:** Enter `F` for Finance, `H` for HR, or `A` for All.
2.  **Date Range:** Press Enter twice to use the default (last 60 days).
3.  **Sensitivity:**
    -   Enter `S` (Strict) to find *more* anomalies (smaller errors).
    -   Enter `C` (Conservative) to find only *big* errors.
4.  **Output Mode:** Enter `3` for Full Analysis (Charts + Reports).

*   **Expected Output**:
    ```text
    --- 1. LOADING & FILTERING DATA ---
    ...
    --- 2. RULE-BASED DETECTION (Strict) ---
    ...
    --- 6. REPORTING (Mode: Full) ---
    Saved Management Insights: .../reports/management_insights.txt
    System Execution Completed Successfully.
    ```

## 6. Step 3: View the Results
Go to the `reports/` folder. You will find:
1.  **`management_insights.txt`**: A manager-friendly summary of high-risk areas.
2.  **`detailed_anomalies.csv`**: A CSV file for analysts showing *why* each record was flagged (Reason column).
3.  **`anomaly_scatter.png`**: A chart showing normal vs. anomalous data points.
4.  **`department_risk.png`**: A bar chart showing which departments have the most risk.
5.  **`system.log`**: A technical audit trail in the main folder.

## 7. How to Configure (Enterprise Feature)
You can change the system behavior **without touching the code**:
1.  Open `src/config.py`.
2.  Change a threshold (e.g., set Finance Max to `1000`).
3.  Re-run `py src/data_generator.py` and `py src/main.py`.

## Troubleshooting
*   **"ModuleNotFoundError"**: Run the install command in Step 3 again.
*   **"File not found"**: Make sure you are in the correct folder. Type `dir` to see if you see the `src` folder.
