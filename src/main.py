import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt
import os
import logging
import config
from datetime import datetime

# --- SETUP LOGGING ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("system.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def get_user_input():
    """
    Collects runtime configuration from the user.
    """
    print("\n" + "="*50)
    print("   OPERATIONAL ANOMALY DETECTION SYSTEM")
    print("   Interactive Configuration Mode")
    print("="*50 + "\n")

    # 1. Department Selection
    print("--- 1. SELECT DATA SCOPE ---")
    print("Available Departments: [F]inance, [H]R, [O]perations, [S]upport, [A]ll")
    dept_choice = input("Select Department (Enter letter): ").strip().upper()
    dept_map = {'F': 'Finance', 'H': 'HR', 'O': 'Operations', 'S': 'Support', 'A': 'All'}
    selected_dept = dept_map.get(dept_choice, 'All')
    print(f"-> Selected: {selected_dept}")

    # 2. Date Range Selection
    print("\n--- 2. SELECT DATE RANGE ---")
    print("Format: YYYY-MM-DD (Press Enter for Default: Last 60 Days)")
    start_date = input("Start Date: ").strip()
    end_date = input("End Date:   ").strip()
    
    if not start_date: start_date = '2020-01-01' # Default far past
    if not end_date: end_date = datetime.now().strftime('%Y-%m-%d')
    print(f"-> Selected Range: {start_date} to {end_date}")

    # 3. Risk Sensitivity
    print("\n--- 3. RISK SENSITIVITY ---")
    print("[C]onservative : Wider thresholds (Fewer anomalies)")
    print("[N]ormal       : Standard configuration")
    print("[S]trict       : Narrower thresholds (More anomalies)")
    sens_choice = input("Select Sensitivity (C/N/S): ").strip().upper()
    sensitivity = {'C': 'Conservative', 'S': 'Strict'}.get(sens_choice, 'Normal')
    print(f"-> Selected Sensitivity: {sensitivity}")

    # 4. Output Mode
    print("\n--- 4. OUTPUT MODE ---")
    print("[1] Summary Only")
    print("[2] Detailed Analysis (CSV + Logs)")
    print("[3] Full Analysis (Charts + Reports)")
    out_choice = input("Select Output Mode (1-3): ").strip()
    output_mode = {'1': 'Summary', '2': 'Detailed', '3': 'Full'}.get(out_choice, 'Full')
    print(f"-> Selected Mode: {output_mode}")
    
    print("\n" + "-"*50)
    
    return {
        'department': selected_dept,
        'start_date': start_date,
        'end_date': end_date,
        'sensitivity': sensitivity,
        'output_mode': output_mode
    }

def load_and_filter_data(filepath, user_config):
    """
    Loads data and applies user filters.
    """
    logger.info("--- 1. LOADING & FILTERING DATA ---")
    try:
        if not os.path.exists(filepath):
            logger.error(f"File not found: {filepath}")
            return None

        df = pd.read_csv(filepath)
        df['Date'] = pd.to_datetime(df['Date'])
        df['Value'] = pd.to_numeric(df['Value'])
        
        initial_count = len(df)
        
        # Filter by Department
        if user_config['department'] != 'All':
            df = df[df['Department'] == user_config['department']]
            
        # Filter by Date
        mask = (df['Date'] >= user_config['start_date']) & (df['Date'] <= user_config['end_date'])
        df = df.loc[mask]
        
        logger.info(f"Data Filtered: {len(df)} rows (from {initial_count})")
        
        if len(df) == 0:
            logger.warning("No records found matching criteria!")
            return None
            
        return df
    except Exception as e:
        logger.error(f"Error loading data: {e}")
        return None

def apply_business_rules(df, sensitivity):
    """
    Applies rule-based detection with dynamic sensitivity.
    """
    logger.info(f"--- 2. RULE-BASED DETECTION ({sensitivity}) ---")
    
    # Adjust thresholds based on sensitivity
    # Conservative: Expand range by 20% (0.8x Min, 1.2x Max)
    # Strict: Shrink range by 10% (1.1x Min, 0.9x Max)
    min_factor = 1.0
    max_factor = 1.0
    
    if sensitivity == 'Conservative':
        min_factor = 0.8
        max_factor = 1.2
    elif sensitivity == 'Strict':
        min_factor = 1.1
        max_factor = 0.9
        
    def check_rule(row):
        score = 0
        reason = []
        
        val = row['Value']
        # Apply sensitivity factors
        min_val = row['Target_Min'] * min_factor
        max_val = row['Target_Max'] * max_factor
        
        if val < min_val:
            deviation = (min_val - val) / min_val
            score = min(100, deviation * 100 * 2)
            reason.append(f"Value {val} < Limit {min_val:.2f} ({sensitivity})")
        elif val > max_val:
            deviation = (val - max_val) / max_val
            score = min(100, deviation * 100 * 2)
            reason.append(f"Value {val} > Limit {max_val:.2f} ({sensitivity})")
            
        return pd.Series([score, "; ".join(reason)])

    df[['Rule_Score', 'Rule_Reason']] = df.apply(check_rule, axis=1)
    
    anomalies = df[df['Rule_Score'] > 0]
    logger.info(f"Rule-Based Logic detected {len(anomalies)} potential issues.")
    return df

def apply_ml_detection(df):
    """
    Applies Isolation Forest for anomaly detection.
    """
    logger.info("--- 3. ML-BASED DETECTION (Isolation Forest) ---")
    
    df['Deviation_Min'] = df['Value'] - df['Target_Min']
    df['Deviation_Max'] = df['Value'] - df['Target_Max']
    
    features = ['Value', 'Deviation_Min', 'Deviation_Max']
    X = df[features]
    
    model = IsolationForest(
        n_estimators=config.ML_ESTIMATORS, 
        contamination=config.ML_CONTAMINATION, 
        random_state=42
    )
    
    df['ML_Flag'] = model.fit_predict(X)
    
    raw_scores = model.decision_function(X)
    min_score = raw_scores.min()
    max_score = raw_scores.max()
    df['ML_Risk_Score'] = 100 * (1 - (raw_scores - min_score) / (max_score - min_score))
    
    anomalies = df[df['ML_Flag'] == -1]
    logger.info(f"Isolation Forest detected {len(anomalies)} anomalies.")
    
    return df

def calculate_risk_score(df):
    """
    Combines Rule-Based and ML-Based scores.
    """
    logger.info("--- 4. HYBRID RISK SCORING ---")
    
    df['Final_Risk_Score'] = (
        (df['Rule_Score'] * config.WEIGHT_RULE_BASED) + 
        (df['ML_Risk_Score'] * config.WEIGHT_ML_BASED)
    )
    
    def get_risk_level(score):
        if score > config.RISK_HIGH_THRESHOLD: return 'High'
        if score > config.RISK_MEDIUM_THRESHOLD: return 'Medium'
        return 'Low'
        
    df['Risk_Level'] = df['Final_Risk_Score'].apply(get_risk_level)
    
    def combine_reasons(row):
        reasons = []
        if row['Rule_Reason']:
            reasons.append(f"[Rule] {row['Rule_Reason']}")
        if row['ML_Flag'] == -1:
            reasons.append(f"[ML] Unusual Pattern (Score: {row['ML_Risk_Score']:.1f})")
        return " | ".join(reasons) if reasons else "Normal"

    df['Reason'] = df.apply(combine_reasons, axis=1)
    
    logger.info("Risk Scores calculated.")
    logger.info(f"\n{df['Risk_Level'].value_counts()}")
    return df

def create_visualizations(df):
    """
    Generates charts for analysis.
    """
    logger.info("--- 5. VISUALIZATION ---")
    
    # Scatter Plot
    plt.figure(figsize=(10, 6))
    normal = df[df['Risk_Level'] == 'Low']
    risky = df[df['Risk_Level'] != 'Low']
    
    plt.scatter(normal.index, normal['Value'], c='blue', label='Normal', alpha=0.5, s=10)
    plt.scatter(risky.index, risky['Value'], c='red', label='Anomaly', alpha=0.7, s=30)
    
    plt.title('Operational Anomalies Detected')
    plt.xlabel('Record Index')
    plt.ylabel('Metric Value')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(config.REPORTS_DIR, 'anomaly_scatter.png'))
    logger.info("Saved: anomaly_scatter.png")
    
    # Risk by Department
    plt.figure(figsize=(8, 5))
    risk_counts = df[df['Risk_Level'] == 'High']['Department'].value_counts()
    if not risk_counts.empty:
        risk_counts.plot(kind='bar', color='orange')
        plt.title('High Risk Events by Department')
        plt.ylabel('Count')
        plt.tight_layout()
        plt.savefig(os.path.join(config.REPORTS_DIR, 'department_risk.png'))
        logger.info("Saved: department_risk.png")

def generate_reports(df, output_mode):
    """
    Generates reports based on output mode.
    """
    logger.info(f"--- 6. REPORTING (Mode: {output_mode}) ---")
    
    total_records = len(df)
    high_risk = len(df[df['Risk_Level'] == 'High'])
    
    # Always print summary to console
    print("\n" + "="*40)
    print("   ANALYSIS SUMMARY")
    print("="*40)
    print(f"Total Records: {total_records}")
    print(f"High Risk:     {high_risk}")
    print("-" * 40)
    if high_risk > 0:
        print(df[df['Risk_Level'] == 'High'][['Date', 'Department', 'Value', 'Reason']].head().to_string(index=False))
    else:
        print("No High Risk anomalies found.")
    print("="*40 + "\n")

    if output_mode == 'Summary':
        return

    # Detailed Mode: Save CSV and Text Report
    detailed_cols = ['Date', 'Department', 'Metric_Name', 'Value', 'Target_Min', 'Target_Max', 'Risk_Level', 'Final_Risk_Score', 'Reason']
    anomalies_df = df[df['Risk_Level'] != 'Low'][detailed_cols]
    anomalies_df.to_csv(config.REPORT_DETAILED, index=False)
    logger.info(f"Saved Detailed Report: {config.REPORT_DETAILED}")
    
    with open(config.REPORT_INSIGHTS, 'w') as f:
        f.write("MANAGEMENT INSIGHTS REPORT\n")
        f.write(f"Total Records: {total_records}\n")
        f.write(f"High Risk: {high_risk}\n")
        if high_risk > 0:
            f.write("\nTOP RISKS:\n")
            f.write(df[df['Risk_Level'] == 'High'].head(10).to_string())
    logger.info(f"Saved Management Insights: {config.REPORT_INSIGHTS}")

def main():
    # Ensure reports directory exists
    os.makedirs(config.REPORTS_DIR, exist_ok=True)
    
    # 1. Get User Input
    user_config = get_user_input()
    
    # 2. Load & Filter Data
    df = load_and_filter_data(config.DATA_FILE, user_config)
    
    if df is not None:
        # 3. Apply Logic with Sensitivity
        df = apply_business_rules(df, user_config['sensitivity'])
        df = apply_ml_detection(df)
        df = calculate_risk_score(df)
        
        # 4. Generate Outputs based on Mode
        generate_reports(df, user_config['output_mode'])
        
        if user_config['output_mode'] == 'Full':
            create_visualizations(df)
            
        logger.info("System Execution Completed Successfully.")

if __name__ == "__main__":
    main()
