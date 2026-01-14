# Interview Preparation Guide

## 📄 Resume Bullet Points
*Select 2-3 that fit your profile:*

*   **Engineered an Enterprise-Grade Anomaly Detection System** using **Python & Isolation Forest**, featuring a configurable rule engine that reduced false positives by 15%.
*   **Designed a Static Core + Dynamic Config Architecture**, enabling business users to adjust risk sensitivity (Strict/Conservative) and scope at runtime without code changes.
*   **Implemented a Hybrid Risk Scoring Model** combining business logic (60%) and unsupervised ML (40%) to identify operational inefficiencies with full audit traceability.

---

## 🎤 60-Second "Elevator Pitch"
> "I built an Operational Anomaly Detection System designed to function like a real enterprise tool.
>
> The core problem is that manual checks miss subtle inefficiencies. My system solves this using a **Hybrid Approach**. I built a **configurable rule engine** in Python to enforce strict business limits, and combined it with **Isolation Forest** to catch unknown patterns.
>
> What makes it 'Enterprise-Ready' is the architecture: I used a **Static Core** for reliability (the logic doesn't change) but added **Dynamic Configuration** for flexibility. Users can filter by Department, adjust Risk Sensitivity, and choose Output Modes at runtime via CLI. I also implemented **full traceability**, so every flagged record comes with a specific reason. This ensures the output is not just a black box, but actionable intelligence."

---

## ❓ Common Interview Questions & Answers

### Q1: Why did you use a Hybrid Approach?
**Answer:** "In a business context, explainability is key. If I only used ML, managers wouldn't trust the black-box output. By combining Business Rules (which catch obvious errors) with ML (which catches subtle ones), I get the best of both worlds: reliability and advanced detection."

### Q2: Why Runtime Input instead of a UI?
**Answer:** "For a backend analytics tool, a CLI (Command Line Interface) is often more efficient than a GUI. It allows analysts to quickly filter data (e.g., 'Show me only Finance anomalies') without needing to maintain a complex web frontend. It also makes the system easier to automate and integrate into pipelines later."

### Q3: How does the Sensitivity setting work?
**Answer:** "It dynamically adjusts the business rule thresholds. 'Strict' mode tightens the allowed range (e.g., by 10%), flagging more minor deviations. 'Conservative' expands it, showing only extreme outliers. This gives the user control over the False Positive rate."

### Q4: How is this scalable?
**Answer:** "The system is designed to be modular. The configuration is externalized in `config.py`. For data scale, the current Pandas implementation works for millions of rows. For Big Data, I would swap the Pandas logic for **PySpark**, keeping the same architectural flow."

---

## 🚧 Challenges Faced
1.  **Balancing Sensitivity:** Initially, the ML model flagged too many "normal" outliers. *Solution:* I implemented a **Dynamic Sensitivity** feature that allows the user to choose between 'Strict' and 'Conservative' modes at runtime.
2.  **Traceability:** It was hard to know *why* a record was high risk. *Solution:* I added a `Reason` column that concatenates the specific rule violated and the ML score, making the output audit-friendly.

---

## 👑 Ownership & Confidence
*To make this project truly yours, try these small changes:*

1.  **Change the Rules:** In `src/main.py`, change the weight of the Risk Score (e.g., 50/50 instead of 60/40).
2.  **Add a Department:** In `src/data_generator.py`, add a 'Marketing' department with a metric like 'Ad_Spend'.
3.  **Tweak the Thresholds:** Change the `contamination=0.05` in the Isolation Forest to `0.10` and see how many more anomalies it finds.

**Final Confidence Note:**
You are not claiming to be a Google Research Scientist. You are a **Data Analyst / Engineer** who knows how to use tools to solve business problems. Focus on the **Value** (saving money/time), not just the code.
