"""CSV loading and validation for Lost in the Wild."""

import csv

location_fields = [
    "location_id",
    "name",
    "type",
    "elevation",
    "risk_level",
    "supplies", ]

trail_fields = [
    "source",
    "destination",
    "distance",
    "travel_time",
    "danger_score",
    "status", ]

def parse_supplies(raw_value: str) -> list[str]:
    cleaned = raw_value.strip()
    if not cleaned or cleaned.lower() == "none":
        return []
    return [item.strip() for item in cleaned.split("|") if item.strip()]

def load_locations(filename: str) -> list[dict]:
    """Load location records from CSV.

    Required conversions:
    - elevation -> int
    - risk_level -> int
    - supplies -> list[str], split on ``|``; ``none`` becomes an empty list

    Raise ValueError for a missing required field or duplicate location_id.
    """
    records: list[dict] = []
    seen_ids: set[str] = set()
    
    with open(filename, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("Missing header row in locations CSV.")
        
        for field in location_fields:
            if field not in reader.fieldnames:
                raise ValueError(f"Missing required column '{field}' in locations CSV.")
        
        for row_num, row in enumerate(reader, start=2):
            for field in location_fields:
                if field == "supplies":
                    continue
                val = row.get(field)
                if val is None or str(val).strip() == "":
                    raise ValueError(
                        f"Row {row_num}: Missing required field '{field}' in location CSV.")
                        
            loc_id = str(row["location_id"]).strip()
            if loc_id in seen_ids:
                raise ValueError(f"Row {row_num}: Duplicate location_id '{loc_id}'.")
                        
            try:
                elevation = int(str(row["elevation"]).strip())
                risk_level = int(str(row["risk_level"]).strip())
            except ValueError as exc:
                raise ValueError(
                    f"Row {row_num}: Invalid integer field in location CSV."
                ) from exc
                        
            seen_ids.add(loc_id)
            raw_supplies = "" if row.get("supplies") is None else str(row["supplies"])
            records.append(
                {
                    "location_id": loc_id,
                    "name": str(row["name"]).strip(),
                    "type": str(row["type"]).strip(),
                    "elevation": elevation,
                    "risk_level": risk_level,
                    "supplies": parse_supplies(str(row["supplies"])),
                }
            )
            
    return records
        

def load_trails(filename: str) -> list[dict]:
    """Load trail records from CSV.

    Required conversions:
    - distance, travel_time, danger_score -> float
    - status -> lowercase string (``open`` or ``closed``)

    Raise ValueError for missing fields, invalid status, or negative weights.
    """
    records: list[dict] = []
    
    with open(filename, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("Missing header row in trails CSV.")
        
        for field in trail_fields:
            if field not in reader.fieldnames:
                raise ValueError(f"Missing required column '{field}' in trails CSV.")
                        
        for row_num, row in enumerate(reader, start=2):
            for field in trail_fields:
                val = row.get(field)
                if val is None or str(val).strip() == "":
                    raise ValueError(
                        f"Row {row_num}: Missing required field '{field}' in trails CSV.")
                        
            status = str(row["status"]).strip().lower()
            if status not in {"open", "closed"}:
                raise ValueError(
                    f"Row {row_num}: Invalid status '{'status'}' in trails CSV."
                )
                        
            try:
                distance = float(str(row["distance"]).strip())
                travel_time = float(str(row["travel_time"]).strip())
                danger_score = float(str(row["danger_score"]).strip())
            except ValueError as exc:
                raise ValueError(
                    f"Row {row_num}: Invalid numeric weihgt in trails CSV."
                ) from exc
                        
            if distance<0 or travel_time<0 or danger_score<0:
                raise ValueError(
                    f"Row {row_num}: Negative weight is not allowed in trails CSV."
                )
                        
            records.append(
                {
                    "source": str(row["source"]).strip(),
                    "destination": str(row["destination"]).strip(),
                    "distance": distance,
                    "travel_time": travel_time,
                    "danger_score": danger_score,
                    "status": status,
                }
            )
    return records