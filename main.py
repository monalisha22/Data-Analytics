import app
import visualiser
import pandas as pd
import os
import time
    
def run_automation():
    conn = app.get_connection()
    
    try:  
        #Extract and clean data 
        print("Starting daily pipeline...")
        df = app.daily_pipeline()
        df.to_sql('sales_table', conn, if_exists= 'replace', index=False)
        print("Database updated successfully")
        
        df_regional = app.profit_analysis(conn, app.query_region)
   
        top_5 = (df_regional.sort_values(by='Margin%', ascending=False).head(5))
        bottom_5 = (df_regional.sort_values(by='Margin%', ascending=True).head(5))
    
        df_regional = pd.concat([top_5, bottom_5])
    
        visualiser.profitable_chart(df_regional)
        print("Pipeline ran successfully. Chart created and saved!")

        print("\n Running Customer Segmentation Analysis")
        df_customer_segment = app.customer_segmentation(conn, app.query_customer_segmentation)
        visualiser.customer_segmentation_chart(df_customer_segment)
        print("Customer segment chart saved as 'customer_segments.png'")

        #checking if file has changed since last refresh
        check_time = time.ctime()
        print(f"\n Running file update check since last time stamp {check_time}")
        filepath = r"C:\Users\monal\automation_project\SampleSuperstore.csv"
        is_updated = app.has_file_changed(filepath)
        if is_updated:
            print(f"File was updated at {check_time}!")
        else:
            print(f"No new update was found at {check_time}!")
        
    except Exception as e:
        print(f"An error occurred during the automation:{e}")
    finally:
        conn.close()

    
if __name__ == "__main__":
    run_automation()