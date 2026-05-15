import os
from snowflake.snowpark import Session

# This mimics how professional apps connect using your .toml settings
connection_parameters = {
    "account": "LVVHERC-OG77072",
    "user": "SnowSuman",
    "password": "skpkskpkskpk1234ABSK",
    "warehouse": "COMPUTE_WH",
    "database": "SAAS_PROJECT_DB",
    "schema": "PUBLIC",
    "role": "ACCOUNTADMIN"
}

def upload_to_snowflake():
    # 1. Create a Session
    session = Session.builder.configs(connection_parameters).create()
    
    try:
        # 2. Define the table schema inside Snowflake
        # We use strings for everything initially to handle the "messy" data formats
        session.sql("""
            CREATE OR REPLACE TABLE RAW_SAAS_DATA (
                USER_ID STRING,
                SUBSCRIPTION_TYPE STRING,
                SIGNUP_DATE STRING,
                MONTHLY_REVENUE STRING,
                COUNTRY STRING
            )
        """).collect()

        # 3. Upload the CSV to a Snowflake Internal Stage
        # This moves the file from your laptop to Snowflake's cloud storage
        print("Uploading CSV to Snowflake stage...")
        session.file.put("messy_saas_data.csv", "@%RAW_SAAS_DATA", auto_compress=True)

        # 4. Copy data from the Stage into the Table
        session.sql("""
            COPY INTO RAW_SAAS_DATA 
            FILE_FORMAT = (TYPE = 'CSV' FIELD_OPTIONALLY_ENCLOSED_BY = '"' SKIP_HEADER = 1)
        """).collect()

        print("✅ Success! Data ingested into SAAS_PROJECT_DB.PUBLIC.RAW_SAAS_DATA")
        
    finally:
        session.close()

if __name__ == "__main__":
    upload_to_snowflake()