import os
import sys
import django
import time
import schedule

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from tracker.scraper import search_and_save
from tracker.alerts import check_alerts


def update_prices():
    print("\n" + "="*50)
    print("Updating prices...")
    print("="*50)
    
    try:
        search_and_save("کاغذ اوریگامی")
        print("Done!")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "="*50)
    print("Checking alerts...")
    print("="*50)
    
    check_alerts()
    
    print("\nFinished!")


if __name__ == "__main__":
    print("Starting scheduler...")
    print("-"*50)
    
    update_prices()
    
    schedule.every(1).hours.do(update_prices)
    
    while True:
        schedule.run_pending()
        time.sleep(60)