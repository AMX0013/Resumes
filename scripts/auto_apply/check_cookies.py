import sqlite3
import shutil
import os

base = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data"
for prof in ["Default", "Profile 2"]:
    cookie_path = os.path.join(base, prof, "Network", "Cookies")
    if os.path.exists(cookie_path):
        tmp_db = os.path.join(r"C:\Users\Amudh", f"tmp_cookies_{prof}.db")
        try:
            shutil.copy2(cookie_path, tmp_db)
            conn = sqlite3.connect(tmp_db)
            cur = conn.cursor()
            cur.execute("SELECT name, expires_utc FROM cookies WHERE host_key LIKE '%linkedin%'")
            rows = cur.fetchall()
            print(f"=== {prof}: found {len(rows)} cookies ===")
            for name, exp in rows:
                print(f"  {name} (exp: {exp})")
            conn.close()
            os.remove(tmp_db)
        except Exception as e:
            print(f"=== {prof} error: {e} ===")
    else:
        print(f"{prof}: cookie path does not exist")
