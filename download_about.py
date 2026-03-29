import urllib.request
import re
import os

url = 'https://ibb.co/jnctc9k'
try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')
        match = re.search(r'<meta property="og:image" content="([^"]+)"', html)
        if match:
            direct_url = match.group(1)
            print(f"Direct URL found: {direct_url}")
            os.makedirs('images', exist_ok=True)
            
            # Download it
            img_req = urllib.request.Request(direct_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(img_req) as img_res:
                with open('images/about_custom.webp', 'wb') as f:
                    f.write(img_res.read())
            print("Downloaded to images/about_custom.webp")
        else:
            print("Could not find og:image")
except Exception as e:
    print(f"Error: {e}")
