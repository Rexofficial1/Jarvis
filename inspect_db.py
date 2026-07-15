import sqlite3
from pathlib import Path

db = Path("database/jarvis.db")

print("="*80)
print("DATABASE:", db.resolve())
print("="*80)

conn = sqlite3.connect(db)

print("\nTABLES")
for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"):
    print(row[0])

print("\nSCHEMA")
for row in conn.execute("SELECT name, sql FROM sqlite_master WHERE type='table' ORDER BY name"):
    print("\n", row[0])
    print(row[1])

print("\nMessages:", conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0])
print("Conversations:", conn.execute("SELECT COUNT(*) FROM conversations").fetchone()[0])

conn.close()
