import sqlite3
import os
import datetime
import shutil

base = r"C:\Users\Amudh\AppData\Local\BraveSoftware\Brave-Browser\User Data"
epoch = datetime.datetime(1601, 1, 1, tzinfo=datetime.timezone.utc)

for root, dirs, files in os.walk(base):
    if "History" in files:
        prof_name = os.path.basename(root)
        hist_path = os.path.join(root, "History")
        tmp = os.path.join(r"C:\Users\Amudh", f"tmp_brave_{prof_name}.db")
        try:
            shutil.copy2(hist_path, tmp)
            conn = sqlite3.connect(tmp)
            cur = conn.cursor()
            cur.execute("SELECT url, title, last_visit_time FROM urls WHERE url LIKE '%linkedin.com%' ORDER BY last_visit_time DESC LIMIT 5")
            rows = cur.fetchall()
            if rows:
                print(f"=== Brave Profile: {prof_name} ===")
                for url, title, lvt in rows:
                    vt = epoch + datetime.timedelta(microseconds=lvt)
                    print(f"  {vt.strftime('%Y-%m-%d %H:%M:%S UTC')} | {title[:40]} | {url[:60]}")
            conn.close()
            os.remove(tmp)
        except Exception as e:
            print(f"Error reading {prof_name}: {e}")
