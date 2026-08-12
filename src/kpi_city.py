import sqlite3
import os

ALLOWED_CITIES = {"Mumbai", "Delhi", "Bangalore", "Chennai"}

def city_kpi(city: str):
    if city not in ALLOWED_CITIES:
        print(f"Error: City '{city}' is not in the allowed cities list")
        return None
    
    db_path = os.path.join('data', 'db', 'analytics.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    query = """
    SELECT 
        COUNT(*) as total_customers,
        AVG(monthly_spend) as avg_spend,
        SUM(churned) as churned_count,
        ROUND(AVG(monthly_spend), 2) as avg_spend_rounded
    FROM customers_raw 
    WHERE city = ?
    """
    
    cursor.execute(query, (city,))
    result = cursor.fetchone()
    conn.close()
    
    if result[0] == 0:
        print(f"City '{city}': No customers found")
    else:
        print(f"City '{city}': {result[0]} customers, Avg Spend: ${result[3]}, Churned: {result[2]}")
    
    return result

if __name__ == '__main__':
    print("=== Testing parameterized SQL (safe from injection) ===")
    city_kpi("Mumbai")
    city_kpi("Mumbai' OR 1=1 --")
