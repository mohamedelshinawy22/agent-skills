import csv, sys
from datetime import date

WAIT_DAYS = 4
MAX_MESSAGES = 2

today = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
with open("log.csv", encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        days = (today - date.fromisoformat(r["last_sent"])).days
        if r["status"] != "مستني":
            print("سيبه:", r["name"], "|", r["status"])
        elif int(r["messages"]) >= MAX_MESSAGES:
            print("كفاية كده:", r["name"])
        elif days >= WAIT_DAYS:
            print("تابع النهارده:", r["name"], "|", days, "أيام")
        else:
            print("لسه بدري:", r["name"])
