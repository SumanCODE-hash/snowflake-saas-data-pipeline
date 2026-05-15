import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_messy_saas_data(rows=1000):
    np.random.seed(42)
    
    data = {
        'USER_ID': np.random.randint(1000, 2000, size=rows),
        'SUBSCRIPTION_TYPE': np.random.choice(['Basic', 'Pro', 'Enterprise', None], size=rows, p=[0.4, 0.3, 0.2, 0.1]),
        'SIGNUP_DATE': [
            (datetime(2023, 1, 1) + timedelta(days=np.random.randint(0, 365))).strftime(
                np.random.choice(['%Y-%m-%d', '%d/%m/%Y', '%m-%d-%Y'])
            ) for _ in range(rows)
        ],
        'MONTHLY_REVENUE': np.random.choice([29.99, 59.99, 199.99, -50.0, np.nan], size=rows, p=[0.4, 0.3, 0.1, 0.1, 0.1]),
        'COUNTRY': np.random.choice(['USA', 'India', 'UK', 'Bangladesh', 'unknown', None], size=rows)
    }
    
    df = pd.DataFrame(data)
    
    # Intentionally add some duplicates
    df = pd.concat([df, df.iloc[:50]], ignore_index=True)
    
    df.to_csv('messy_saas_data.csv', index=False)
    print("✅ messy_saas_data.csv generated in your folder!")

if __name__ == "__main__":
    generate_messy_saas_data()