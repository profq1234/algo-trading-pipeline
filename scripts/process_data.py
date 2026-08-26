from pyspark.sql import SparkSession
import pyspark.sql.functions as F
import time

# 1. Start the Session (Connect to the Master Brain)
spark = SparkSession.builder \
    .appName("MassiveDataCrunching") \
    .getOrCreate()

print("\n--- Spark Session Started! Master is ready. ---")
start_time = time.time()

# 2. Generate Massive Dummy Data (10 Million rows)
# Note: numPartitions=100 ka matlab Master isko 100 tukdon mein todega aur Workers ko baantega
print("--- Generating 10 Million rows of dummy data... ---")
df = spark.range(0, 10000000, numPartitions=100)

# 3. The 'Heavy' Calculation (Simulating Data Parsing & Aggregation)
# Hum randomly stocks ko 0-99 IDs de rahe hain aur unka average/max price nikal rahe hain
print("--- Sending work to the Brawn (Worker Nodes)... ---")
processed_df = df.withColumn("stock_id", (F.col("id") % 100).cast("string")) \
                 .withColumn("price", F.rand() * 1000) \
                 .groupBy("stock_id") \
                 .agg(F.avg("price").alias("avg_price"), F.max("price").alias("max_price"))

# 4. Trigger the computation (Collect brings the final small result back to Master)
result = processed_df.collect()

end_time = time.time()
print(f"--- BOOM! Job Completed in {round(end_time - start_time, 2)} seconds! ---")
print(f"--- Sample Result for Stock '0': {result[0]} ---\n")

spark.stop()
