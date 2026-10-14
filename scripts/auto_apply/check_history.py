import sqlite3
import shutil
import os
import datetime

base = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data"
epoch = datetime.datetime(1601, 1, 1, tzinfo=datetime.timezone.utc)

for prof in ["Default", "Profile 2", "Profile 4", "Profile 5", "Profile 7", "Profile 8"]:
    hist_path = os.path.join(base, prof, "History")
    if os.path.exists(hist_path):
        tmp_db = os.path.join(r"C:\Users\Amudh", f"tmp_hist_{prof}.db")
        try:
            shutil.copy2(hist_path, tmp_db)
            conn = sqlite3.connect(tmp_db)
            cur = conn.cursor()
            cur.execute("SELECT url, title, last_visit_time FROM urls WHERE url LIKE '%linkedin.com%' ORDER BY last_visit_time DESC LIMIT 1")
            row = cur.fetchone()
            if row:
                url, title, lvt = row
                vt = epoch + datetime.timedelta(microseconds=lvt)
                print(f"[{prof}] Last visit: {vt.strftime('%Y-%m-%d %H:%M:%S UTC')} | {title[:40]} | {url[:60]}")
            else:
                print(f"[{prof}] No LinkedIn visits")
            conn.close()
            os.remove(tmp_db)
        except Exception as e:
            print(f"[{prof}] error: {e}")
