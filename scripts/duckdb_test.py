import duckdb
import time

start_time = time.time()
print("🦆 Quack! Booting DuckDB (Zero Daemons, Pure Speed)...")

# DuckDB can run SQL queries directly on CSV files without loading them fully!
query = """
    SELECT timestamp, stock, trade_type, slippage, pnl
    FROM read_csv_auto('data/tick_data.csv')
    WHERE pnl < 0
"""

# Execute and fetch results as a list of tuples
result = duckdb.sql(query).fetchall()

print("\n🔍 Anomalies (Losses) found by DuckDB:")
for row in result:
    print(f"Time: {row[0]}, Stock: {row[1]}, PnL: {row[4]}")

end_time = time.time()
print(f"\n⏱️ DuckDB execution completed in {round(end_time - start_time, 4)} seconds.")
