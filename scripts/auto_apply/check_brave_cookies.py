import sqlite3
import shutil
import os

db = r"C:\Users\Amudh\AppData\Local\BraveSoftware\Brave-Browser\User Data\Default\Network\Cookies"
tmp = r"C:\Users\Amudh\tmp_brave_cookies.db"

try:
    shutil.copy2(db, tmp)
    conn = sqlite3.connect(tmp)
    cur = conn.cursor()
    cur.execute("SELECT name, hex(substr(encrypted_value, 1, 4)) FROM cookies WHERE name = 'li_at'")
    rows = cur.fetchall()
    print("Brave li_at cookies:", rows)
    conn.close()
    os.remove(tmp)
except Exception as e:
    print("Error:", e)
