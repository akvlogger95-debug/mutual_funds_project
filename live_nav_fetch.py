import os
import requests
import pandas as pd

RAW_DATA_PATH = os.path.join("data", "raw")
os.makedirs(RAW_DATA_PATH, exist_ok=True)

def download_fund_data(scheme_code, filename):
    url = f"https://api.mfapi.in/mf/{scheme_code}"
    print(f"Downloading data for code {scheme_code}...")
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            raw_json = response.json()
            daily_prices = raw_json.get('data', [])
            
            df = pd.DataFrame(daily_prices)
            
            output_file = os.path.join(RAW_DATA_PATH, f"{filename}.csv")
            df.to_csv(output_file, index=False)
            print(f"✅ Saved file successfully: {filename}.csv")
        else:
            print(f"❌ Failed to download code {scheme_code}")
    except Exception as e:
        print(f"⚠️ Error: {e}")

if __name__ == "__main__":
    # Download HDFC Data
    download_fund_data("125497", "hdfc_top_100_live")
    
    # Download Bluechip Data files
    bluechip_funds = {
        "119551": "sbi_bluechip",
        "120503": "icici_bluechip",
        "118632": "nippon_large_cap",
        "119092": "axis_bluechip",
        "120841": "kotak_bluechip"
    }
    
    for code, name in bluechip_funds.items():
        download_fund_data(code, name)