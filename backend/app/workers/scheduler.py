import time
from datetime import datetime
print(f"[{datetime.utcnow()}] Worker scheduler started (demo mode - no real collection)")
print("Collectors intervals: health 5m, inventory 15m, github 1h, cost 6h, snapshot daily")
# simple loop keeps container alive
while True:
    time.sleep(60)
    print(f"[{datetime.utcnow()}] heartbeat - collectors would run here (demo)")
