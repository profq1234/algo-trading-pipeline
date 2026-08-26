import subprocess
import urllib.request
import json
import time
from datetime import datetime

# Logging setup
LOG_FILE = "logs/automation.log"

def log_step(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = f"[{timestamp}] {message}"
    print(f"-> {log_entry}")
    with open(LOG_FILE, "a") as f:
        f.write(log_entry + "\n")

def main():
    log_step("PIPELINE INITIATED: Money Machine v7.2 Automated Workflow")

    # 1. API Verification
    log_step("Fetching Global Market Timezone API...")
    try:
        req = urllib.request.Request(
            "http://date.jsontest.com", 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        response = urllib.request.urlopen(req, timeout=5)
        api_data = json.loads(response.read())
        log_step(f"API Success! Current Market Sync Time: {api_data['time']}")
    except Exception as e:
        log_step(f"API Warning: {e}. Network blocked. Switching to Fallback local time.")
        log_step(f"Fallback Sync Time: {datetime.now().strftime('%H:%M:%S')}")

    # 2. Ephemeral Cluster Spin-Up
    log_step("Spinning up Ephemeral Spark Cluster...")
    subprocess.run("docker compose up -d", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    log_step("Waiting 15 seconds for Master and Worker nodes to boot...")
    time.sleep(15)

    # 3. Deploy Code (DYNAMIC CONTAINER ID FIX)
    log_step("Locating exact Master Node container ID...")
    # Yeh command dynamically master node ka ID nikalegi
    container_id = subprocess.check_output("docker compose ps -q spark-master", shell=True).decode().strip()
    
    log_step(f"Deploying PySpark calculations to Master Node ({container_id[:8]})...")
    subprocess.run(f"docker cp scripts/process_data.py {container_id}:/tmp/", shell=True)
    
    log_step("Executing Distributed Job across Workers...")
    result = subprocess.run(
        "docker compose exec -T spark-master /spark/bin/spark-submit --master spark://spark-master:7077 /tmp/process_data.py", 
        shell=True, capture_output=True, text=True
    )
    
    # Save the heavy calculation results to a separate file
    with open("logs/spark_output.log", "w") as f:
        f.write(result.stdout)
    log_step("Spark computation complete! Results saved to logs/spark_output.log.")

    # 4. Teardown
    log_step("Tearing down cluster to free up laptop RAM...")
    subprocess.run("docker compose down", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    log_step("PIPELINE COMPLETED SUCCESSFULLY.")

if __name__ == "__main__":
    main()
