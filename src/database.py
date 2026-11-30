import os
import pymysql
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

def load_csv_to_mysql(csv_path):
    print("1. Loading CSV into pandas...")
    df = pd.read_csv(csv_path)
    
    # Handle any missing values before sending to MySQL
    df['CustomerID'] = df['CustomerID'].fillna(0).astype(int)
    df['Description'] = df['Description'].fillna('Unknown')
    
    print(f"2. Connecting to MySQL...")
    conn = get_connection()
    cursor = conn.cursor()

    print("3. Clearing old data (if any)...")
    cursor.execute("TRUNCATE TABLE clean_transactions")

    print("4. Inserting data (this takes a minute)...")
    # Convert DataFrame to list of tuples for MySQL
    data_tuples = [tuple(row) for row in df.itertuples(index=False, name=None)]
    
    # Insert in batches of 5000 for speed
    batch_size = 5000
    query = """
        INSERT INTO clean_transactions 
        (InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country, Revenue) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    
    for i in range(0, len(data_tuples), batch_size):
        batch = data_tuples[i:i + batch_size]
        cursor.executemany(query, batch)
        conn.commit()
        print(f"   Inserted {min(i + batch_size, len(data_tuples))} rows...")

    print("5. Verifying row count...")
    cursor.execute("SELECT COUNT(*) FROM clean_transactions")
    db_count = cursor.fetchone()[0]
    print(f"   Rows in MySQL: {db_count}")
    print(f"   Rows in CSV: {len(df)}")
    
    if db_count == len(df):
        print("✅ SUCCESS! Database and CSV match perfectly.")
    else:
        print("❌ WARNING: Row counts do not match!")

    conn.close()

if __name__ == "__main__":
    BASE_DIR = r"D:\nikita_intership\business-intelligence-copilot"
    CLEAN_DATA = os.path.join(BASE_DIR, "data", "clean_transactions.csv")
    
    load_csv_to_mysql(CLEAN_DATA)