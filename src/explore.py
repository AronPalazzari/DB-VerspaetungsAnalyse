from pathlib import Path
import json
from datetime import datetime

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

# die neueste Datei im Ordner nehmen
files = sorted(RAW_DIR.glob("departures_*.json"))
latest = files[-1]
print(f"Lese: {latest}")

#Json -> Python-Dict
data = json.loads(latest.read_text(encoding="utf-8"))

# for dep in data["departures"]:
#     transport = dep["transport"]
#     name = transport.get("journeyDescription")
#     ausgefallen = dep.get("cancelled", False) # wandelt none in false um
#
#     geplant = datetime.fromisoformat(dep["timeSchedule"])
#     aktuell = datetime.fromisoformat(dep["time"])
#
#     differenz = aktuell - geplant
#     #Minuten berechnen
#     verspaetung = int(differenz.total_seconds() // 60)
#
#     print(name, geplant.strftime("%H:%M"), verspaetung, ausgefallen)


def parse_departure(dep: dict) -> dict:
    transport = dep["transport"]

    geplant = datetime.fromisoformat(dep["timeSchedule"])
    aktuell = datetime.fromisoformat(dep["time"])
    verspaetung = int((aktuell - geplant).total_seconds() // 60)

    return {
        "journey_id": dep["journeyId"],
        "line_name": transport.get("journeyDescription"),
        "time_schedule": geplant,
        "time_actual_or_forecast": aktuell,
        "delay_minutes": verspaetung,
        "cancelled": dep.get("cancelled", False),
        "eva_number": dep["evaNumber"],
        "category": transport.get("category"),
        "journey_number": transport.get("journeyNumber"),
        "time_type": dep.get("timeType"),
        "platform_actual": dep.get("platform", {}).get("name"),
        "platform_schedule": dep.get("platformSchedule", {}).get("name"),
    }

for dep in data["departures"]:
    zeile = parse_departure(dep)
    print(zeile)