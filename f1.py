import requests
import sqlite3
import os

# --- Fetch data from OpenF1 ---
url = "https://api.openf1.org/v1/drivers?session_key=9158"
response = requests.get(url)
drivers = response.json()

# --- Set up database ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "f1.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS drivers (
        driver_number INTEGER,
        full_name TEXT,
        team_name TEXT,
        country_code TEXT,
        headshot_url TEXT
    )
""")

cursor.execute("DELETE FROM drivers")

for driver in drivers:
    cursor.execute(
        "INSERT INTO drivers VALUES (?, ?, ?, ?, ?)",
        (
            driver.get("driver_number"),
            driver.get("full_name"),
            driver.get("team_name"),
            driver.get("country_code"),
            driver.get("headshot_url")
        )
    )

conn.commit()

# --- Confirm it worked ---
cursor.execute("SELECT * FROM drivers ORDER BY team_name")
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\n✅ Done! Database saved.")


# 2024 race results


results_url = "https://api.openf1.org/v1/sessions?year=2024&session_type=Race"
results_response = requests.get(results_url)
races = results_response.json()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS races (
        session_key INTEGER,
        race_name TEXT,
        location TEXT,
        date TEXT,
        country_name TEXT
    )
""")

cursor.execute("DELETE FROM races")

for race in races:
    cursor.execute(
        "INSERT INTO races VALUES (?, ?, ?, ?, ?)",
        (
            race.get("session_key"),
            race.get("session_name"),
            race.get("location"),
            race.get("date_start"),
            race.get("country_name")
        )
    )

# 2024 final championship points
points_data = [
    (1, "Max VERSTAPPEN", 437),
    (4, "Lando NORRIS", 374),
    (16, "Charles LECLERC", 356),
    (81, "Oscar PIASTRI", 292),
    (44, "Lewis HAMILTON", 275),
    (55, "Carlos SAINZ", 290),
    (63, "George RUSSELL", 235),
    (14, "Fernando ALONSO", 200),
    (11, "Sergio PEREZ", 152),
    (18, "Lance STROLL", 24),
    (10, "Pierre GASLY", 42),
    (22, "Yuki TSUNODA", 30),
    (27, "Nico HULKENBERG", 31),
    (23, "Alexander ALBON", 12),
    (31, "Esteban OCON", 23),
    (20, "Kevin MAGNUSSEN", 16),
    (2, "Logan SARGEANT", 4),
    (24, "ZHOU Guanyu", 6),
    (77, "Valtteri BOTTAS", 0),
    (40, "Liam LAWSON", 2),
]

cursor.execute("""
    CREATE TABLE IF NOT EXISTS points (
        driver_number INTEGER,
        full_name TEXT,
        points INTEGER
    )
""")

cursor.execute("DELETE FROM points")

for p in points_data:
    cursor.execute("INSERT INTO points VALUES (?, ?, ?)", p)

conn.commit()
print("points saved!")

conn.commit()
print("races saved!")

conn.close()