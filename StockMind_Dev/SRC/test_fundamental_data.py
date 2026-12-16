import sqlite3

from stockmind.shared.config.settings import Settings
settings = Settings.load()

connection = sqlite3.connect(
    settings.database_path
)

cursor = connection.cursor()

cursor.execute(
    """
    SELECT *
    FROM fundamental_data
    """
)

rows = cursor.fetchall()

print(
    f"Anzahl Datensätze: {len(rows)}"
)

for row in rows[:3]:

    print(row)

connection.close()