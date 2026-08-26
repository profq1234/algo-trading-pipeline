import json
import os
from datetime import datetime

# Serverless Environments usually mount temporary storage at /tmp
# Par local simulation ke liye hum ek 'reports' folder banayenge
REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def fetch_todays_logs():
    """
    Simulating the ingestion of Money Machine v7.2 daily logs.
    In production, this would read from your MinIO/S3 bucket.
    """
    return [
        {"stock": "RELIANCE", "trade_type": "Timezone Arbitrage", "pnl": 150.50, "status": "SUCCESS"},
        {"stock": "NCC", "trade_type": "Timezone Arbitrage", "pnl": -34.00, "status": "LOSS"},
        {"stock": "TCS", "trade_type": "Timezone Arbitrage", "pnl": 85.00, "status": "SUCCESS"}
    ]

def lambda_handler(event, context):
    """
    This is the standard entry point for AWS Lambda / Cloud Functions.
    It takes an event (trigger data), does the heavy lifting, and dies instantly.
    """
    print(f"[{datetime.now().strftime('%H:%M:%S')}] ⚡ SERVERLESS INSTANCE WOKEN UP.")
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Parsing Money Machine v7.2 Logs...")
    
    daily_trades = fetch_todays_logs()
    
    total_pnl = 0
    anomalies = []
    
    # Core Logic: Calculating net PnL and flagging bad slippages/losses
    for trade in daily_trades:
        total_pnl += trade['pnl']
        if trade['pnl'] < 0:
            anomalies.append(trade)
            
    # Generating the JSON summary report
    report_data = {
        "date": datetime.now().strftime('%Y-%m-%d'),
        "total_trades": len(daily_trades),
        "net_pnl": total_pnl,
        "anomalies_detected": anomalies
    }
    
    report_file = f"{REPORTS_DIR}/summary_{datetime.now().strftime('%Y%m%d')}.json"
    
    with open(report_file, "w") as f:
        json.dump(report_data, f, indent=4)
        
    print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ REPORT GENERATED: {report_file}")
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Net PnL: Rs {total_pnl} | Anomalies Found: {len(anomalies)}")
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🛑 FUNCTION EXECUTION COMPLETE. RELEASING RESOURCES.")
    
    return {"statusCode": 200, "body": "Summary Complete"}

if __name__ == "__main__":
    # Local testing hook. In actual AWS, you don't need this block.
    # The cloud provider directly calls lambda_handler().
    lambda_handler(event=None, context=None)
