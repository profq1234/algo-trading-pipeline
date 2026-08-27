from pyspark.sql import SparkSession
import time

# Start a timer to see how fast local mode is
start_time = time.time()

print("🚀 Booting Apache Spark in LOCAL MODE (Pseudo-Distributed)...")

# THE MAGIC LINE: master("local[*]") tells Spark to use all local laptop CPU cores
spark = SparkSession.builder \
    .appName("LocalModeDebugging") \
    .master("local[*]") \
    .getOrCreate()

# Load the local CSV file
df = spark.read.csv("data/tick_data.csv", header=True, inferSchema=True)

# Run a quick aggregation to find our anomaly
print("\n🔍 Searching for anomalies (Losses)...")
losses = df.filter(df["pnl"] < 0)

losses.show()

# Stop the engine
spark.stop()

end_time = time.time()
print(f"⏱️ Local execution completed in {round(end_time - start_time, 2)} seconds.")
