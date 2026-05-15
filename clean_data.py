from snowflake.snowpark import Session
from snowflake.snowpark.functions import col, cast, to_date, when_matched
import pandas as pd

connection_parameters = {
    "account": "LVVHERC-OG77072",
    "user": "SnowSuman",
    "password": "skpkskpkskpk1234ABSK",
    "warehouse": "COMPUTE_WH",
    "database": "SAAS_PROJECT_DB",
    "schema": "PUBLIC",
    "role": "ACCOUNTADMIN"
}

def clean_saas_data():
    session = Session.builder.configs(connection_parameters).create()
    
    # 1. Create a Snowpark DataFrame from the RAW table
    df_raw = session.table("RAW_SAAS_DATA")
    
    # 2. Transformation Logic
    df_clean = df_raw.drop_duplicates("USER_ID") \
        .with_column("MONTHLY_REVENUE", col("MONTHLY_REVENUE").cast("float")) \
        .filter(col("MONTHLY_REVENUE") > 0) # Remove those negative outliers!
    
    # 3. Save the "Gold" version back to Snowflake
    df_clean.write.mode("overwrite").save_as_table("CLEAN_SAAS_DATA")
    
    print("✨ Transformation Complete! 'CLEAN_SAAS_DATA' table created.")
    session.close()

if __name__ == "__main__":
    clean_saas_data()