import os

# --- FILE PATHS ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
REPORTS_DIR = os.path.join(BASE_DIR, '..', 'reports')

DATA_FILE = os.path.join(DATA_DIR, 'operational_data.csv')
REPORT_SUMMARY = os.path.join(REPORTS_DIR, 'summary_report.txt')
REPORT_DETAILED = os.path.join(REPORTS_DIR, 'detailed_anomalies.csv')
REPORT_INSIGHTS = os.path.join(REPORTS_DIR, 'management_insights.txt')

# --- DEPARTMENT RULES & THRESHOLDS ---
# Externalized business rules for easy adjustment
DEPARTMENT_RULES = {
    'Finance': {
        'metric': 'Transaction_Amount',
        'min': 50,
        'max': 5000,
        'unit': 'USD'
    },
    'HR': {
        'metric': 'Overtime_Hours',
        'min': 0,
        'max': 20,
        'unit': 'Hours'
    },
    'Operations': {
        'metric': 'Delivery_Time_Mins',
        'min': 30,
        'max': 120,
        'unit': 'Minutes'
    },
    'Support': {
        'metric': 'Ticket_Resolution_Time_Mins',
        'min': 5,
        'max': 60,
        'unit': 'Minutes'
    }
}

# --- ANOMALY DETECTION SETTINGS ---
# Probability of generating an anomaly in synthetic data
ANOMALY_PROBABILITY = 0.05

# Isolation Forest Settings
ML_CONTAMINATION = 0.05
ML_ESTIMATORS = 100

# --- RISK SCORING WEIGHTS ---
# How much weight to give each component in the final score
WEIGHT_RULE_BASED = 0.60
WEIGHT_ML_BASED = 0.40

# Risk Level Thresholds
RISK_HIGH_THRESHOLD = 75
RISK_MEDIUM_THRESHOLD = 40
