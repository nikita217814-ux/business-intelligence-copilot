import pandas as pd
import os

def clean_data(input_path, output_path):
    print("1. Loading raw data...")
    df = pd.read_excel(input_path)
    print(f"   Original rows: {len(df)}")

    print("2. Dropping missing CustomerIDs...")
    # Customers ke bina hum analysis nahi kar sakte
    df = df.dropna(subset=['CustomerID'])
    
    print("3. Removing cancellations (Invoice starts with 'C')...")
    # Cancelled orders ko hatao
    df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

    print("4. Removing returns (Negative Quantity)...")
    # Negative quantity wale rows hatao
    df = df[df['Quantity'] > 0]

    print("5. Removing bad prices (UnitPrice <= 0)...")
    # Zero ya negative price wale items hatao
    df = df[df['UnitPrice'] > 0]

    print("6. Creating Revenue column (Quantity * UnitPrice)...")
    # Nayi Revenue column banao
    df['Revenue'] = df['Quantity'] * df['UnitPrice']

    print("7. Formatting dates...")
    # Date ko sahi format mein convert karo
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    print(f"   Cleaned rows: {len(df)}")
    
    # Ensure data folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print(f"8. Saving clean data to {output_path}...")
    df.to_csv(output_path, index=False)
    print("Done! ✅")

if __name__ == "__main__":
    # Apne computer ka exact path yahan daalein (jaise aapne notebook mein daala tha)
    BASE_DIR = r"D:\nikita_intership\business-intelligence-copilot"
    
    RAW_DATA = os.path.join(BASE_DIR, "data", "Online Retail.xlsx")
    CLEAN_DATA = os.path.join(BASE_DIR, "data", "clean_transactions.csv")
    
    clean_data(RAW_DATA, CLEAN_DATA)