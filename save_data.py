import os
import pandas as pd
from datetime import datetime

# Define the file path where your research data will be saved
DATA_FILE = "experimental_results.xlsx"

def log_interaction(step, user_profile, user_message, ai_response):
    """
    Logs every message and response into an Excel spreadsheet for statistical analysis.
    """
    new_data = {
        "Timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Experimental_Phase": [step],        
        "User_Expertise_Profile": [user_profile],  
        "User_Input": [user_message],
        "AI_Response": [ai_response]
    }
    
    df_new = pd.DataFrame(new_data)
    
    if not os.path.exists(DATA_FILE):
        df_new.to_excel(DATA_FILE, index=False)
    else:
        df_existing = pd.read_excel(DATA_FILE)
        df_combined = pd.concat([df_existing, df_new], ignore_index=True)
        df_combined.to_excel(DATA_FILE, index=False)