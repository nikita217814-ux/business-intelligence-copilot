
import pandas as pd
import numpy as np
from database import get_connection
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

def get_product_daily_sales(stock_code):
    query = f"""
        SELECT 
            DATE(InvoiceDate) AS date,
            SUM(Quantity) AS total_quantity
        FROM clean_transactions
        WHERE StockCode = '{stock_code}'
        GROUP BY DATE(InvoiceDate)
        ORDER BY date
    """
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def evaluate_forecast(stock_code):
    print(f"Fetching data for product: {stock_code}")
    df = get_product_daily_sales(stock_code)
    df['date'] = pd.to_datetime(df['date'])
    
    # Missing dates ko 0 se fill karo (kyunki har din sales nahi hoti)
    df = df.set_index('date').asfreq('D').fillna(0).reset_index()

    if len(df) < 10:
        print("Not enough data for this product!")
        return

    # Time-based split (first 80% train, last 20% test)
    split_idx = int(len(df) * 0.8)
    train = df.iloc[:split_idx]
    test = df.iloc[split_idx:]

    # --- 1. BASELINE MODEL (Last week's demand) ---
    # Simple logic: Aaj ki demand = pichle hafte ke same din ki demand
    test_baseline_pred = test['total_quantity'].shift(7).fillna(train['total_quantity'].iloc[-7:].mean())

    # --- 2. FEATURE ENGINEERING FOR ML ---
    # ML model ko date, day of week, aur pichle dinon ka data dena hoga
    df['dayofweek'] = df['date'].dt.dayofweek
    df['month'] = df['date'].dt.month
    df['lag_1'] = df['total_quantity'].shift(1)
    df['lag_7'] = df['total_quantity'].shift(7)
    df['rolling_mean_7'] = df['total_quantity'].shift(1).rolling(7).mean()
    df = df.dropna() # Pehli kuch rows mein lag nahi hoga, unhe hatao
    
    # Split again after feature engineering
    split_idx = int(len(df) * 0.8)
    train_ml = df.iloc[:split_idx]
    test_ml = df.iloc[split_idx:]

    features = ['dayofweek', 'month', 'lag_1', 'lag_7', 'rolling_mean_7']
    
    # --- 3. ML MODEL (Random Forest) ---
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(train_ml[features], train_ml['total_quantity'])
    test_ml_pred = model.predict(test_ml[features])

    # --- 4. METRICS CALCULATION ---
    def calculate_metrics(actual, predicted):
        mae = mean_absolute_error(actual, predicted)
        rmse = np.sqrt(mean_squared_error(actual, predicted))
        # WAPE = Total absolute error / Total actual
        wape = (np.sum(np.abs(actual - predicted)) / np.sum(actual)) * 100
        return mae, rmse, wape

    base_mae, base_rmse, base_wape = calculate_metrics(test['total_quantity'], test_baseline_pred)
    ml_mae, ml_rmse, ml_wape = calculate_metrics(test_ml['total_quantity'], test_ml_pred)

    print("\n--- BASELINE MODEL ---")
    print(f"MAE: {base_mae:.2f}, RMSE: {base_rmse:.2f}, WAPE: {base_wape:.2f}%")
    
    print("\n--- MACHINE LEARNING MODEL (Random Forest) ---")
    print(f"MAE: {ml_mae:.2f}, RMSE: {ml_rmse:.2f}, WAPE: {ml_wape:.2f}%")

if __name__ == "__main__":
    # Top-selling product ka stock code daaliye
    evaluate_forecast('22423') 

  


