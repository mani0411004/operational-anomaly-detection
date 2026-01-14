import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import config  # Import the new configuration

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

def generate_data(num_rows=500):
    """
    Generates a synthetic dataset based on rules in config.py.
    """
    print("Generating synthetic data using Enterprise Config...")
    
    departments = list(config.DEPARTMENT_RULES.keys())
    
    data = []
    start_date = datetime.now() - timedelta(days=60)
    
    for i in range(num_rows):
        dept = random.choice(departments)
        rule = config.DEPARTMENT_RULES[dept]
        
        metric_name = rule['metric']
        target_min = rule['min']
        target_max = rule['max']
        
        # Generate Date
        date = start_date + timedelta(days=random.randint(0, 60))
        date_str = date.strftime('%Y-%m-%d')
        
        # Generate Employee ID
        emp_id = f"EMP_{random.randint(100, 150)}"
        
        # Determine if this record should be an anomaly
        is_anomaly = random.random() < config.ANOMALY_PROBABILITY
        
        if is_anomaly:
            # Anomaly: Value significantly outside range
            if random.random() > 0.5:
                # High spike
                value = target_max * random.uniform(1.5, 3.0)
            else:
                # Low drop (ensure non-negative if logic implies)
                value = target_min * random.uniform(0.1, 0.5)
        else:
            # Normal behavior: Value within range
            value = random.uniform(target_min, target_max)
            
        # Round value for readability
        value = round(value, 2)
        
        data.append([date_str, dept, metric_name, value, target_min, target_max, emp_id])
        
    # Create DataFrame
    columns = ['Date', 'Department', 'Metric_Name', 'Value', 'Target_Min', 'Target_Max', 'Employee_ID']
    df = pd.DataFrame(data, columns=columns)
    
    # Sort by date
    df = df.sort_values(by='Date').reset_index(drop=True)
    
    # Save to CSV using config path
    df.to_csv(config.DATA_FILE, index=False)
    print(f"Data generated successfully! Saved to {config.DATA_FILE}")
    print(f"Total Rows: {len(df)}")
    print(df.head())

if __name__ == "__main__":
    generate_data()
