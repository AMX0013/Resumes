import sqlite3
import shutil
import os

base = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data"
for prof in ["Default", "Profile 2"]:
    login_path = os.path.join(base, prof, "Login Data")
    if os.path.exists(login_path):
        tmp_db = os.path.join(r"C:\Users\Amudh", f"tmp_logins_{prof}.db")
        try:
            shutil.copy2(login_path, tmp_db)
            conn = sqlite3.connect(tmp_db)
            cur = conn.cursor()
            cur.execute("SELECT origin_url, username_value FROM logins WHERE origin_url LIKE '%linkedin%'")
            rows = cur.fetchall()
            print(f"=== {prof}: found {len(rows)} logins ===")
            for r in rows:
                print(" ", r)
            conn.close()
            os.remove(tmp_db)
        except Exception as e:
            print(f"=== {prof} error: {e} ===")
    else:
        print(f"{prof}: login path does not exist")
