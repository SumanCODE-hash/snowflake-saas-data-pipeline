from snowflake.snowpark import Session
from snowflake.snowpark.functions import sum as sum_, count

connection_parameters = {
    "account": "LVVHERC-OG77072",
    "user": "SnowSuman",
    "password": "skpkskpkskpk1234ABSK",
    "warehouse": "COMPUTE_WH",
    "database": "SAAS_PROJECT_DB",
    "schema": "PUBLIC",
    "role": "ACCOUNTADMIN"
}

def calculate_kpis():
    session = Session.builder.configs(connection_parameters).create()
    
    # Load the clean data
    df = session.table("CLEAN_SAAS_DATA")
    
    # Calculate MRR and Total Users
    # We group by nothing to get the total, or you could group by COUNTRY
    kpi_summary = df.select(
        sum_("MONTHLY_REVENUE").alias("TOTAL_MRR"),
        count("USER_ID").alias("ACTIVE_USERS")
    )
    
    # Save this as a permanent view/table for the dashboard
    kpi_summary.write.mode("overwrite").save_as_table("SAAS_METRICS_SUMMARY")
    
    print("🚀 KPI Summary Table created!")
    session.close()

if __name__ == "__main__":
    calculate_kpis()