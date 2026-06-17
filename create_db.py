import sqlite3

conn = sqlite3.connect(
    "database/zensky.db"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts(

id INTEGER PRIMARY KEY AUTOINCREMENT,

name TEXT,

company TEXT,

email TEXT,

phone TEXT,

service TEXT,

message TEXT,

created_at TIMESTAMP
DEFAULT CURRENT_TIMESTAMP

)
""")

conn.commit()

conn.close()

print("Database Created")