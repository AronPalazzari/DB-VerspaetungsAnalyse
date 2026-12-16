import os
from dotenv import load_dotenv
import requests
from pathlib import Path
import json
from datetime import datetime

load_dotenv()

def get_required_env(var_name: str) -> str:
    value = os.getenv(var_name)
    if not value:
        raise RuntimeError(f"{var_name} fehlt in der .env oder ist leer")

    return value


url = "https://apis.deutschebahn.com/db-api-marketplace/apis/open-boards/v1/departures"
headers = {
    "DB-Api-Key": get_required_env("DB_CLIENT_SECRET"),
    "DB-Client-Id": get_required_env("DB_CLIENT_ID"),
    "Content-Type": "application/json",
}

payload = {
    "stopPlaceOrStation": {
        "evaNumbers": ["8000207"]
    }
}

response = requests.post(url, headers=headers, json=payload, timeout=10)
print(response.status_code)

if not response.ok:
    print(response.text[:500])
    raise SystemExit(1)

data = response.json()
out_dir = Path("../data/raw")
out_dir.mkdir(parents=True, exist_ok=True)

ts = datetime.now().strftime("%Y%m%d_%H%M%S")
out_file = out_dir / f"departures_8000207_{ts}.json"

out_file.write_text(
    json.dumps(data, indent=2, ensure_ascii=False),
    encoding="utf-8",
)
print(f"Gespeichert: {out_file}")




