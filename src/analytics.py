import pandas as pd
from database import get_connection

# === DB Connection ===
def run_query(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df 

# === KPI Function ===
def get_kpis():
    query = """
        SELECT 
            ROUND(SUM(Revenue), 2) AS total_revenue,
            COUNT(DISTINCT InvoiceNo) AS total_orders,
            ROUND(SUM(Revenue) / COUNT(DISTINCT InvoiceNo), 2) AS avg_order_value,
            COUNT(DISTINCT CustomerID) AS total_customers
        FROM clean_transactions
    """
    return run_query(query)

# === Top Products Function ===
def get_top_products(limit=10):
    query = f"""
        SELECT 
            StockCode,
            Description,
            ROUND(SUM(Revenue), 2) AS total_revenue,
            SUM(Quantity) AS total_quantity
        FROM clean_transactions
        GROUP BY StockCode, Description
        ORDER BY total_revenue DESC
        LIMIT {limit}
    """
    return run_query(query)

# === Monthly Trend Function ===
def get_monthly_trend():
    query = """
        SELECT 
            DATE_FORMAT(InvoiceDate, '%Y-%m') AS month,
            ROUND(SUM(Revenue), 2) AS revenue,
            COUNT(DISTINCT InvoiceNo) AS total_orders
        FROM clean_transactions
        GROUP BY month
        ORDER BY month
    """
    return run_query(query)

# === Country Performance Function ===
def get_country_performance(limit=10):
    query = f"""
        SELECT 
            Country,
            ROUND(SUM(Revenue), 2) AS total_revenue,
            COUNT(DISTINCT CustomerID) AS total_customers
        FROM clean_transactions
        GROUP BY Country
        ORDER BY total_revenue DESC
        LIMIT {limit}
    """
    return run_query(query)

# === TEST BLOCK (Sabse aakhri mein) ===
if __name__ == "__main__":
    print("--- KPIs ---")
    print(get_kpis())
    
    print("\n--- TOP 5 PRODUCTS ---")
    print(get_top_products(limit=5))
    
    print("\n--- MONTHLY TREND ---")
    print(get_monthly_trend())
    
    print("\n--- TOP 5 COUNTRIES ---")
    print(get_country_performance(limit=5))