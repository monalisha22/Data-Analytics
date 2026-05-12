import pandas as pd
import sqlite3
import os
import time

query_region = """ 
    SELECT "Region","Sub-Category", SUM(Sales) as Total_sales, SUM(Profit) as Total_profit
    FROM sales_table
    GROUP BY "Region", "Sub-Category"
    Order BY "Region" ASC, Total_profit Desc
"""
query_customer_segmentation = """
    SELECT "Ship Mode", SUM(Sales) as Total_sales, SUM(Profit) as Total_profit
    FROM sales_table 
    GROUP BY "Ship Mode"
"""
            
def get_connection():
    return sqlite3.connect('superstore_data.db')

def profit_analysis(conn, query_region):    
    df_regional = pd.read_sql_query(query_region, conn)
    df_regional['Margin%'] = (df_regional['Total_profit']/df_regional['Total_sales']).fillna(0) *100

    print("\nRegional Performance")
    print("="*25)
    print("\nTop performing region by profit margin")
    print("="*25)
    print(df_regional.sort_values(by='Margin%', ascending=False).head(5))
    print("="*25)
    print("\nBottom performing region by profit margin")
    print(df_regional.sort_values(by='Margin%', ascending=True).head(5))
    print("*"*80)
    return df_regional

def customer_segmentation(conn, query_customer_segmentation):
    df_customer_segment = pd.read_sql_query(query_customer_segmentation, conn)
    df_customer_segment['Margin%'] = (df_customer_segment['Total_profit']/df_customer_segment['Total_sales']).fillna(0) *100
    print("\nCustomer Class Summary")
    print(df_customer_segment.sort_values(by='Margin%', ascending=False))
    print("*"*80)
    return df_customer_segment
     
def daily_pipeline():
    #load the file
    df = pd.read_csv(r"C:\Users\monal\automation_project\SampleSuperstore.csv")
    #statistics before cleaning data for Data Quality Assurance
    #1. check for null or missing values
    missing_info = pd.DataFrame({
        'Missing Values' : df.isnull().sum(),
        'Percentage(%)' : (df.isnull().sum()/len(df))*100
    })
    missing_info = missing_info.reset_index()
    missing_info.index = missing_info.index + 1

    # 3. Rename columns so 'index' becomes 'Feature'
    missing_info.columns = ['Feature', 'Missing Values', 'Percentage(%)']

    print("="*80)
    print("Data Health Report")
    print("-"*80)
    print(missing_info)
    print("-"*80)

    #checking duplicates
    #status of dropping duplicates
    status_before = len(df)
    df = df.drop_duplicates()
    status_after = len(df)
    print(f"Before checking the duplicate values: {status_before}")
    print(f"After checking the duplicate values: {status_after}")
    print("="*80)
    if status_before == status_after:
        print(f"There are no duplicates. Total rows: {len(df)}")
    else:
        dropped_count = status_before - status_after
        print(f"Duplicates found. Total duplicate rows: {dropped_count}")

    print("-"*80)
    return df   


def has_file_changed(filepath):
    """Checks if the file was modified in the last 24 hours."""
    if not os.path.exists(filepath):
        return False
    
    file_mod_time = os.path.getmtime(filepath)
    current_time = time.time()
    
    # 86400 seconds = 24 hours
    return (current_time - file_mod_time) < 86400

def run_all_analysis():
    df_clean = daily_pipeline()
    if df_clean is None: return  
    conn = get_connection()
    
    try:
        df_clean.to_sql('sales_table', conn, if_exists='replace', index = False)
        print('Database sucessfully created and connection established')
        print(f"Location of the database: {os.path.abspath('superstore_data.db')}")

        print("*"*80)

        #passing the connection to different functions
        regional_df = profit_analysis(conn, "Region")
        shipmode_df = customer_segmentation(conn, "Ship Mode")
        return regional_df, shipmode_df
    finally:
        conn.close()

print("Comms with main.py")

if __name__ == "__main__":
    run_all_analysis()



