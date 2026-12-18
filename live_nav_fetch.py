
import requests
import pandas as pd
import time
import os

schemes = {
    "HDFC Top 100 Direct": "125497",
    "SBI Bluechip": "119551",
    "ICICI Bluechip": "120503",
    "Nippon Large Cap": "118632",
    "Axis Bluechip": "119092",
    "Kotak Bluechip": "120841"
}

records = []

os.makedirs("data/processed", exist_ok=True)

for name, code in schemes.items():
    try:
        response = requests.get(
            f"https://api.mfapi.in/mf/{code}",
            timeout=30
        )
        response.raise_for_status()
        result = response.json()

        for item in result.get("data", []):
            records.append({
                "scheme_name": name,
                "scheme_code": code,
                "date": item.get("date"),
                "nav": item.get("nav")
            })

        print("Fetched:", name)

    except Exception as e:
        print("Error:", name, e)

    time.sleep(0.5)

df = pd.DataFrame(records)

if not df.empty:
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df.to_csv("data/processed/live_nav_fetch.csv", index=False)
    print("NAV data saved:", len(df), "records")
