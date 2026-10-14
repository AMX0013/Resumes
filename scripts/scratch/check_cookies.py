import sqlite3
import shutil
import os

def check_domains(db_path, label):
    tmp = os.path.expandvars(r'%TEMP%\tmp_cookies.db')
    try:
        shutil.copy2(db_path, tmp)
        conn = sqlite3.connect(tmp)
        cur = conn.cursor()
        cur.execute("SELECT DISTINCT host_key FROM cookies WHERE host_key LIKE '%google%' OR host_key LIKE '%greenhouse%'")
        rows = [r[0] for r in cur.fetchall()]
        print(f"=== {label} ({len(rows)} matching domains) ===")
        for r in sorted(rows)[:10]:
            print(" ", r)
        conn.close()
        if os.path.exists(tmp):
            os.remove(tmp)
    except Exception as e:
        print(f"{label} err: {e}")

check_domains(os.path.expandvars(r'%LOCALAPPDATA%\BraveSoftware\Brave-Browser\User Data\Default\Network\Cookies'), 'Brave Default')
check_domains(os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\User Data\Profile 2\Network\Cookies'), 'Chrome Profile 2')
