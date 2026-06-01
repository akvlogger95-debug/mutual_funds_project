import os
import pandas as pd

RAW_PATH = os.path.join("data", "raw")
PROCESSED_PATH = os.path.join("data", "processed")
os.makedirs(PROCESSED_PATH, exist_ok=True)

# List of all your 10 required project files
files = [
    "fund_master.csv", "nav_history.csv", "amfi_sector_allocations.csv", "fund_manager_profiles.csv",
    "hdfc_top_100_live.csv", "sbi_bluechip.csv", "icici_bluechip.csv", 
    "nippon_large_cap.csv", "axis_bluechip.csv", "kotak_bluechip.csv"
]

print("="*50)
print("🚀 TASK 3: LOADING & INSPECTING ALL 10 DATASETS")
print("="*50)

for file in files:
    file_path = os.path.join(RAW_PATH, file)
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        print(f"\n📄 File: {file}")
        print(f"   🔹 Shape (Rows, Columns): {df.shape}")
        print(f"   🔹 Columns & Types:")
        print(df.dtypes)
        print(f"   🔹 First 2 Rows:\n{df.head(2).to_string(index=False)}")
        print("-" * 40)
    else:
        print(f"⚠️ Warning: {file} not found in raw folder.")

print("\n" + "="*50)
print("🔍 TASK 6: EXPLORING FUND MASTER PROPERTIES")
print("="*50)

master_file_path = os.path.join(RAW_PATH, "fund_master.csv")
if os.path.exists(master_file_path):
    master_df = pd.read_csv(master_file_path)
    print(f"Unique Fund Houses: {master_df['fund_house'].unique()}")
    print(f"Unique Categories: {master_df['category'].unique()}")
    print(f"Unique Sub-Categories: {master_df['sub_category'].unique()}")
    print(f"Unique Risk Grades: {master_df['risk_grade'].unique()}")
else:
    print("⚠️ fund_master.csv missing. Please make sure step 1 ran correctly.")

print("\n" + "="*50)
print("✅ TASK 7: AMFI CODE VALIDATION SUMMARY")
print("="*50)

history_file_path = os.path.join(RAW_PATH, "nav_history.csv")
if os.path.exists(master_file_path) and os.path.exists(history_file_path):
    history_df = pd.read_csv(history_file_path)

    master_codes = set(master_df['scheme_code'])
    history_codes = set(history_df['scheme_code'])

    # Check if everything matches up
    missing_in_history = master_codes - history_codes

    print(f"Total Unique Codes in Master: {len(master_codes)}")
    print(f"Total Unique Codes in History: {len(history_codes)}")

    if len(missing_in_history) == 0:
        print("🎉 Data Quality Check Passed: Every master code exists in the history file!")
    else:
        print(f"⚠️ Data Quality Warning: Missing codes in history -> {missing_in_history}")

    # Save cleaned master file to processed folder as a project deliverable
    master_df.to_csv(os.path.join(PROCESSED_PATH, "cleaned_fund_master.csv"), index=False)
    print("\n💾 Saved cleaned data to data/processed/cleaned_fund_master.csv")
else:
    print("⚠️ Data missing to perform validation checks.")