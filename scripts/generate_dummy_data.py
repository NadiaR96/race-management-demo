import random
import uuid
import json
from datetime import datetime, timedelta

# -----------------------------
# 1. Participants
# -----------------------------
first_names = ["Alex", "Sam", "Jordan", "Taylor", "Casey", "Morgan", "Riley", "Jamie"]
last_names = ["Smith", "Brown", "Johnson", "Williams", "Lee", "Taylor", "Evans", "White"]

num_participants = 20
participants = []
for _ in range(num_participants):
    participants.append({
        "participant_id": str(uuid.uuid4()),
        "first_name": random.choice(first_names),
        "last_name": random.choice(last_names),
        "team": None
    })

# -----------------------------
# 2. Teams for Pair Race
# -----------------------------
teams = ["Team A", "Team B", "Team C", "Team D", "Team E"]
pair_participants = random.sample(participants, 10)  # 5 pairs
for i, p in enumerate(pair_participants):
    p["team"] = teams[i // 2]  # Assign 2 participants per team

# -----------------------------
# 3. Series
# -----------------------------
series_list = []
for s in range(1, 3):  # Two series
    series_list.append({
        "series_id": str(uuid.uuid4()),
        "series_name": f"Series {s}",
        "overall_winner": None
    })

# -----------------------------
# 4. Races
# -----------------------------
races = []
race_id_counter = 1

# Series races (5 per series)
for series in series_list:
    for r in range(1, 6):
        races.append({
            "race_id": str(uuid.uuid4()),
            "race_name": f"{series['series_name']} - Race {r}",
            "date": (datetime.now() - timedelta(days=7*r)).strftime("%Y-%m-%d"),
            "series_id": series["series_id"],
            "type": "individual"
        })
        race_id_counter += 1

# Standalone individual race
races.append({
    "race_id": str(uuid.uuid4()),
    "race_name": "Standalone Individual Race",
    "date": datetime.now().strftime("%Y-%m-%d"),
    "series_id": None,
    "type": "individual"
})

# Pair race
races.append({
    "race_id": str(uuid.uuid4()),
    "race_name": "Pair Race",
    "date": datetime.now().strftime("%Y-%m-%d"),
    "series_id": None,
    "type": "pair"
})

# -----------------------------
# 5. Generate Results
# -----------------------------
results = []

for race in races:
    # pick participants
    if race["type"] == "individual":
        race_participants = random.sample(participants, min(len(participants), 10))
    else:  # pair
        race_participants = [p for p in participants if p["team"] is not None]

    for p in race_participants:
        finish_minutes = random.randint(20, 40)
        finish_seconds = random.randint(0, 59)
        results.append({
            "race_id": race["race_id"],
            "participant_id": p["participant_id"],
            "team": p["team"] if race["type"] == "pair" else None,
            "finish_time": f"0:{finish_minutes:02d}:{finish_seconds:02d}"
        })

# -----------------------------
# 6. Calculate Series Winners
# -----------------------------
for series in series_list:
    # sum total finish times per participant in this series
    participant_times = {}
    for race in [r for r in races if r["series_id"] == series["series_id"]]:
        for res in [res for res in results if res["race_id"] == race["race_id"]]:
            # convert finish_time to seconds
            m, s = map(int, res["finish_time"].split(":")[1:])
            total_sec = m*60 + s
            participant_times[res["participant_id"]] = participant_times.get(res["participant_id"], 0) + total_sec
    # lowest total time wins
    winner_id = min(participant_times, key=participant_times.get)
    series["overall_winner"] = winner_id

# -----------------------------
# 7. Save to JSON files
# -----------------------------
with open("participants.json", "w") as f:
    json.dump(participants, f, indent=2)

with open("races.json", "w") as f:
    json.dump(races, f, indent=2)

with open("results.json", "w") as f:
    json.dump(results, f, indent=2)

with open("series.json", "w") as f:
    json.dump(series_list, f, indent=2)

print("Dummy data generated: participants.json, races.json, results.json, series.json")