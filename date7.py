from datetime import datetime, timezone
from zoneinfo import ZoneInfo

utc_now = datetime.now(timezone.utc)  # ✅ built-in UTC
ist_time = utc_now.astimezone(ZoneInfo("Asia/Kolkata"))

print("UTC Time:", utc_now.strftime("%Y-%m-%d %H:%M:%S %Z %z"))
print("IST Time:", ist_time.strftime("%Y-%m-%d %H:%M:%S %Z %z"))
