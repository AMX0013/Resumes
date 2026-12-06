import urllib.request
import json
import time

# Step 1: Get the fresh search token from UST
ts = int(time.time() * 1000)
token_url = f"https://www.ust.com/services/search?currentDate={ts}"
req = urllib.request.Request(token_url, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Referer': 'https://www.ust.com/en/jobsearch'
})

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        token_data = json.loads(resp.read().decode('utf-8'))
        token = token_data.get('token')
        print("Obtained fresh Coveo token:", token[:40], "...")
except Exception as e:
    print("Error fetching token:", e)
    # fallback to cached token
    with open("scripts/scratch/captured_jobsearch_apis.json", "r", encoding="utf-8") as f:
        apis = json.load(f)
    token = apis[0]['data']['token']
    print("Using cached token:", token[:40], "...")

# Step 2: Query Coveo for all US jobs
coveo_url = "https://ustglobalproduction4ggrtx7v.org.coveo.com/rest/search/v2?organizationId=ustglobalproduction4ggrtx7v"

all_us_jobs = []
first_result = 0
number_of_results = 100

while True:
    payload = {
        "aq": "@country==\"United States of America\"",
        "numberOfResults": number_of_results,
        "firstResult": first_result,
        "pipeline": "jobs-search-pipeline"
    }
    
    post_data = json.dumps(payload).encode('utf-8')
    coveo_req = urllib.request.Request(coveo_url, data=post_data, headers={
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json;charset=UTF-8',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Origin': 'https://www.ust.com',
        'Referer': 'https://www.ust.com/'
    })
    
    try:
        with urllib.request.urlopen(coveo_req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            total = data.get('totalCount', 0)
            total_filtered = data.get('totalCountFiltered', 0)
            results = data.get('results', [])
            all_us_jobs.extend(results)
            print(f"Fetched {len(results)} jobs (offset {first_result}, totalFiltered: {total_filtered})")
            
            if len(results) < number_of_results or len(all_us_jobs) >= total_filtered:
                break
            first_result += len(results)
    except Exception as e:
        print("Error querying Coveo:", e)
        break

print(f"\nTotal US jobs fetched: {len(all_us_jobs)}")

# Save all US jobs
with open("scripts/scratch/all_ust_us_jobs.json", "w", encoding="utf-8") as f:
    json.dump(all_us_jobs, f, indent=2)

print("Saved scripts/scratch/all_ust_us_jobs.json")
