# Operational Anomaly & Inefficiency Detection System - Concept & Design

## 1. Problem Understanding

### What are Operational Anomalies & Inefficiencies?
**Operational Anomalies** are unexpected events or patterns in business processes that deviate significantly from the norm.
**Inefficiencies** are consistent patterns of waste, delay, or suboptimal performance.

**Simple Analogy:**
Imagine a factory line.
- **Normal:** Producing 100 units per hour.
- **Anomaly:** Suddenly producing 0 units for 10 minutes (Machine breakdown?).
- **Inefficiency:** Consistently producing only 80 units per hour due to slow manual checks.

### Why is this a real problem?
Companies lose millions due to undetected errors, fraud, and wasted resources. Manual checks (Excel spreadsheets, spot checks) fail because:
- **Volume:** Too much data for humans to review.
- **Speed:** Issues are found too late (end of month vs. real-time).
- **Complexity:** Subtle patterns (e.g., small thefts across many accounts) are hard to spot.

---

## 2. Real-Life Context (Examples)

| Industry | Scenario | Anomaly / Inefficiency | Impact |
| :--- | :--- | :--- | :--- |
| **Finance** | Expense Claims | An employee claims $500 for a taxi ride that usually costs $50. | Potential fraud or policy violation. |
| **HR** | Overtime Hours | A department logs 200% more overtime than usual without extra workload. | Burnout risk or payroll error. |
| **Operations** | Delivery Time | A specific delivery route consistently takes 4 hours instead of 2. | Fuel waste, customer dissatisfaction. |
| **Support** | Ticket Resolution | A support agent closes tickets in 10 seconds (too fast) or 5 days (too slow). | Poor service quality or metric gaming. |

---

## 3. Data Design

We will simulate a dataset representing **Daily Operational Metrics** across different departments.

### Schema (Columns)

| Column Name | Type | Description |
| :--- | :--- | :--- |
| `Date` | Date | The date of the record. |
| `Department` | String | The business unit (e.g., Sales, IT, Ops, HR). |
| `Metric_Name` | String | What is being measured (e.g., 'Processing Time', 'Cost', 'Error Rate'). |
| `Value` | Float | The actual recorded value. |
| `Target_Min` | Float | The lower bound of the expected/safe range. |
| `Target_Max` | Float | The upper bound of the expected/safe range. |
| `Employee_ID` | String | ID of the person/team responsible (for granularity). |

---

## 5. Project Architecture (Static Core + Dynamic Config)

The system follows a professional **Static Core + Dynamic Configuration** architecture:

1.  **Dynamic Input:** User selects Scope (Dept/Date) and Sensitivity (Strict/Conservative).
2.  **Data Ingestion:** Load raw operational data (CSV) and filter based on Input.
3.  **Rule-Based Detection (Static):** Apply business rules with dynamic thresholds.
4.  **ML-Based Detection (Static):** Use **Isolation Forest** to find hidden anomalies.
5.  **Risk Scoring (Static):** Combine Rule + ML outputs into a Risk Score (0-100).
6.  **Reporting (Dynamic):** Generate charts and summaries based on Output Mode.

---

## 9. Machine Learning Concept: Isolation Forest

**Why Isolation Forest?**
Most ML algorithms try to learn what "Normal" looks like. Isolation Forest does the opposite: it tries to **isolate** anomalies.

**Simple Explanation:**
Imagine you have a basket of red apples and one green apple.
- If you randomly slice through the data, it's very easy to separate the green apple (it's different).
- It takes many more cuts to isolate a specific red apple from other red apples.

**In Technical Terms:**
- Anomalies are "few and different".
- The algorithm builds random decision trees.
- Points that are isolated quickly (short path in the tree) are likely anomalies.
- Points that take deep paths to isolate are normal.
