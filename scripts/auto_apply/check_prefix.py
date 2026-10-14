import sqlite3
import os

db_path = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data\Default\Network\Cookies"
conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("SELECT name, hex(substr(encrypted_value, 1, 4)) FROM cookies WHERE name = 'li_at'")
rows = cur.fetchall()
for r in rows:
    print("Default li_at prefix:", r)
conn.close()

db_path2 = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data\Profile 2\Network\Cookies"
conn2 = sqlite3.connect(db_path2)
cur2 = conn2.cursor()
cur2.execute("SELECT name, hex(substr(encrypted_value, 1, 4)) FROM cookies WHERE name = 'li_at'")
rows2 = cur2.fetchall()
for r in rows2:
    print("Profile 2 li_at prefix:", r)
conn2.close()
