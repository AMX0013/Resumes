import urllib.request
import sys

sys.stdout.reconfigure(encoding='utf-8')

urls = [
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9nyFh2AwNbRGBxqXCyd4enPnx6YgYzEZhjvWYd8_dMruhmue8iRCT-U_-fd5I6FtMlF3T1Xy5MREMfMHcAUIb48RBWsCsJUa0ygs0wjeywnJ1WPv4qQQwEs2jStQa2Orchfl-EHbjsO-pHA==",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhXtHxt_ushJ4AyyEYTrqas-OtGaEYqrPMEY2mDThrRv-y5AgvzdOaYU4wsvPprzTGxyMiwhw9bMSSFEMB5SzQqogqFvSfJpYnFnsGU83Aw-7L57HmUTIU1cXzpR9GPGfZplWRS1yVI4ekyzrk1rMhFyUQrLG2Q9jGhM5-gHG5kSf66DM9aciK8K25gzoCOGj986PyOCga4pWurU_YC4A50MjQDMxyRy9ykCeyN7k=",
    "https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhH47MnKDTJomdxzuHhSF7bcbGIQxgw1ZhJki1MWw8jzl1VB02a7JP9LZBAZrr4ge2LfxqTR1t8aogk2GfXC3baYu1NwYkFuH22Og-9Hvsnn89EHkksuT5xZiYn0FlcZ4_TJ3cgt7QjgrHdS0N2350wh-sn5vLHltImzD5blcJuyO2mThqYpaaVWlshZneFvFq6z8b0u-4PYqi"
]

for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        resp = urllib.request.urlopen(req)
        print('Resolved URL:', resp.url)
    except Exception as e:
        print('Error resolving:', e)
