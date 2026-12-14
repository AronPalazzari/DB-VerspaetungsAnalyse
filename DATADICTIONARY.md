# Data Dictionary

## Rohdaten

| Spaltenname | Typ | Bsp | Bedeutung |
| :--- | :--- | :--- | :--- |
| evaNumber | String | `"8000207"` | Bahnhof-/Haltestellen-ID |
| journeyId | String | `"20261212-..."` | Eindeutige ID der Zugfahrt an diesem Tag |
| departureId | String | `"8000207_D_1"` | ID des Abfahrtseintrags an dieser Station |
| transport.line.name | String | `"S6"` | Linienname |
| transport.category | String | `"S"` | Zug-/Produktkategorie |
| transport.journeyNumber | Integer | `31629` | Zug-/Fahrtnummer |
| transport.direction.stopPlaces[].evaNumber | String | `"8000085"` | EVA-ID der Ziel-/Richtungshaltestelle |
| timeSchedule | String (ISO-Zeit) | `"2026-12-12T19:17:00+01:00"` | Geplante Abfahrtszeit laut Fahrplan |
| time | String (ISO-Zeit) | `"2026-12-12T19:18:00+01:00"` | Aktuelle oder prognostizierte Abfahrtszeit |
| timeType | String | `"PREVIEW"` | Art der Zeitangabe (z. B. Prognose oder Fahrplan) |
| platform.name | String | `"10 A-B"` | Aktuelles Gleis |
| platformSchedule.name | String | `"10 A-B"` | Geplantes Gleis |
| messages | List[Integer] | `[13, 14]` | IDs zugehöriger Meldungen/Hinweise |                                     |

