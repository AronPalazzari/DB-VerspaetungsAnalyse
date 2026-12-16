from pathlib import Path
import json

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

# die neueste Datei im Ordner nehmen
files = sorted(RAW_DIR.glob("departures_*.json"))
latest = files[-1]
print(f"Lese: {latest}")

data = json.loads(latest.read_text(encoding="utf-8"))

for dep in data["departures"]:
    transport = dep["transport"]
    name = transport.get("journeyDescription")
    geplant = dep["timeSchedule"]
    aktuell = dep["time"]
    print(name, geplant, aktuell)