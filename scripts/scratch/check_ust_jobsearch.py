import urllib.request
import re

req = urllib.request.Request('https://www.ust.com/en/jobsearch', headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    resp = urllib.request.urlopen(req)
    html = resp.read().decode('utf-8', errors='ignore')
    print('Length:', len(html))
    
    # Look for coveo templates
    templates = re.findall(r'<script[^>]*type=["\']text/underscore["\'][^>]*>(.*?)</script>', html, re.DOTALL)
    print('Templates count:', len(templates))
    for t in templates:
        print('--- Template ---')
        print(t[:500])
        print('...\n')
        
    # Also find any other script containing CoveoResultLink or href
    result_links = re.findall(r'<a[^>]+class=["\'][^"\']*CoveoResultLink[^"\']*["\'][^>]*>', html)
    print('Result link tags:', result_links)
    
    # Search for ripplehire in the html
    rh_matches = re.findall(r'https?://[^\s"\']*ripplehire[^\s"\']*', html)
    print('RippleHire URLs:', set(rh_matches))
    
except Exception as e:
    print('Error:', e)
