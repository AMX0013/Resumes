import urllib.request

url = "https://www.ust.com/jobs/10000005805"
req = urllib.request.Request(url, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none'
})

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        print(f"Redirecting ({code}) to: {newurl}")
        return None

opener = urllib.request.build_opener(NoRedirect)
try:
    with opener.open(req, timeout=10) as resp:
        print("Status:", resp.status)
        print("Headers:", resp.headers)
except Exception as e:
    print("Result:", e)
