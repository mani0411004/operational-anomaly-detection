# Architecture Guide: Static Core + Dynamic Configuration

This document explains the **Architectural Philosophy** of your project. This is what differentiates a "Script" from a "System".

## 1. The Architecture: Static Core + Dynamic Config

Your system is built on a professional principle: **"Logic is Static, Behavior is Dynamic."**

### A. The Static Core (The Engine)
These parts of your code **DO NOT CHANGE** at runtime. They are the stable "engine" of your car.
1.  **Data Pipeline:** Loading, cleaning, and type-checking.
2.  **Anomaly Logic:** The math behind "Value > Max" or "Isolation Forest".
3.  **Risk Scoring:** The formula `(Rule * 0.6) + (ML * 0.4)`.
4.  **Reporting:** The format of the CSV and Text files.

**Why Static?**
- **Reliability:** If logic changed every time, you couldn't trust the results.
- **Auditability:** Auditors need to know exactly how the system works.
- **Maintenance:** It's easier to fix bugs in one central place.

### B. Dynamic Configuration (The Steering Wheel)
These parts **DO CHANGE** at runtime based on user input. They control where the car goes.
1.  **Scope:** Which Department? Which Date Range?
2.  **Sensitivity:** Strict vs. Conservative thresholds.
3.  **Output:** Summary vs. Full Report.

**Why Dynamic?**
- **Flexibility:** Different managers care about different things.
- **Efficiency:** You don't want to run a full analysis just to check one department.

---

## 2. Input – Process – Output Flow

| Stage | What it is | Example |
| :--- | :--- | :--- |
| **INPUT** | **Configuration** (Not Data) | User selects "Finance", "Strict Mode", "Last 30 Days". |
| **PROCESS** | **Static Analytics Pipeline** | System loads data -> Filters for Finance -> Applies Strict Rules -> Runs ML -> Calculates Scores. |
| **OUTPUT** | **Actionable Intelligence** | "8 High Risk Transactions found in Finance." (Report + Charts). |

---

## 3. Interview Positioning (Critical)

### The 30-Second Explanation
> "I designed this system using a **Static Core with Dynamic Configuration** architecture.
> The core analytics engine—data cleaning, ML models, and risk scoring—is static to ensure reliability and auditability.
> However, I added a dynamic configuration layer that allows users to control the **Scope** (Department/Dates) and **Sensitivity** (Strict/Normal) at runtime.
> This makes the system stable enough for enterprise use, but flexible enough for daily operations."

### Q: Why not make everything dynamic? (e.g., let users choose ML models)
**Answer:** "Because that introduces **risk and complexity**. Business users aren't Data Scientists—they shouldn't be tweaking ML hyperparameters. They care about *Business Outcomes* (finding fraud), not algorithms. By keeping the core static, I ensure the system is robust and foolproof."

### Q: Why no frontend UI?
**Answer:** "For a backend analytics tool, a **CLI (Command Line Interface)** is often superior. It allows for faster iteration, easier automation (e.g., running via Cron jobs), and direct integration into data pipelines. A UI adds overhead without improving the core analytical value."

---

## 4. Final Confidence Check

You have built the correct thing.
- **Real Enterprise Systems** work exactly like this (e.g., Splunk, Datadog backend agents).
- **You are not 'just running a script'.** You are operating a configurable system.
- **You are ready.** You understand the *Why*, the *How*, and the *Architecture*.

**Go crush that interview.**
