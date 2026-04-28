import schedule
import time
from datetime import datetime
from extract import extract
from transform import transform
from load import load

def run_pipeline():
    """
    Full ETL pipeline:
    Extract → Transform → Load
    """
    print("\n" + "="*50)
    print(f"🚀 PIPELINE RUN STARTED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*50)
    
    try:
        # STEP 1: EXTRACT
        print("\n📥 EXTRACT PHASE")
        raw_records, filepath = extract()
        
        if not raw_records:
            print("❌ Pipeline stopped — no data extracted.")
            return
        
        # STEP 2: TRANSFORM
        print("\n🔄 TRANSFORM PHASE")
        clean_records = transform(raw_records)
        
        if not clean_records:
            print("❌ Pipeline stopped — no records after transformation.")
            return
        
        # STEP 3: LOAD
        print("\n📤 LOAD PHASE")
        load(clean_records)
        
        print("\n✅ PIPELINE RUN COMPLETE")
        
    except Exception as e:
        print(f"\n💥 PIPELINE FAILED WITH ERROR: {e}")
        # In real DE work, this is where you'd send an alert (email/Slack)

if __name__ == "__main__":
    # Run immediately once
    run_pipeline()
    
    # Then schedule to run every hour
    schedule.every(1).hours.do(run_pipeline)
    
    print("\n⏰ Pipeline scheduled to run every hour. Press Ctrl+C to stop.")
    
    while True:
        schedule.run_pending()
        time.sleep(60)  # check every minute