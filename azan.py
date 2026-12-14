import json
import urllib.request
from datetime import datetime, timezone

CITY = "kermanshah"
COUNTRY = "Iran"

today = datetime.now(timezone.utc).strftime("%d-%m-%Y")

url = (
    "https://api.aladhan.com/v1/timingsByCity/"
    f"{today}?city={CITY}&country={COUNTRY}&method=7"
)

with urllib.request.urlopen(url, timeout=20) as response:
    data = json.loads(response.read().decode("utf-8"))

timings = data["data"]["timings"]

print("AZAN AUTOMATION")
print("======================")
print("City:", CITY)
print("Date:", today)

for name in ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]:
    print(f"{name}: {timings[name]}")

print("======================")
print("Daily prayer schedule generated successfully.")
