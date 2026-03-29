import urllib.request
import json
import os

links = [
"https://i.ibb.co/LXyMhh0N/2023-04-20-1.webp",
"https://i.ibb.co/HLg1DrS6/2023-04-20-2.webp",
"https://i.ibb.co/PzNW540B/2023-04-20-3.webp",
"https://i.ibb.co/dsSW5S9t/2023-04-20.webp",
"https://i.ibb.co/G127B9M/Pics-Art-09-09-12-46-32.webp",
"https://i.ibb.co/FkWxwjgf/scallop-poy.webp",
"https://i.ibb.co/s9y9c3dG/unnamed-2.webp",
"https://i.ibb.co/DHdBcKks/unnamed-3.webp",
"https://i.ibb.co/YTZGyHHF/unnamed-4.webp",
"https://i.ibb.co/V02r2JpW/unnamed-5.webp",
"https://i.ibb.co/h1CHsq4h/unnamed-6.webp",
"https://i.ibb.co/rKB0H7RQ/unnamed-7.webp",
"https://i.ibb.co/5WW1Z8Xw/unnamed-8.webp",
"https://i.ibb.co/pjFv6Tyq/unnamed-9.webp",
"https://i.ibb.co/R431jMXH/unnamed-11.webp",
"https://i.ibb.co/j9RFzznp/unnamed-12.webp",
"https://i.ibb.co/kgKcVmnh/unnamed-13.webp",
"https://i.ibb.co/84sbNssr/unnamed-14.webp",
"https://i.ibb.co/yFShrPDM/unnamed-15.webp",
"https://i.ibb.co/svMNqx8G/unnamed-16.webp",
"https://i.ibb.co/nsdFphvz/unnamed-17.webp",
"https://i.ibb.co/TDnVPSch/unnamed-18.webp",
"https://i.ibb.co/CL4xK6v/unnamed-19.webp",
"https://i.ibb.co/bM5NNWQc/unnamed-20.webp",
"https://i.ibb.co/vCkzs0jD/unnamed-21.webp",
"https://i.ibb.co/8gNDw0W1/unnamed-22.webp",
"https://i.ibb.co/MkCdYk2d/unnamed-23.webp",
"https://i.ibb.co/r2Bn8sr5/unnamed-24.webp",
"https://i.ibb.co/27Fb0R1y/unnamed-25.webp",
"https://i.ibb.co/ycGJyjVP/unnamed-26.webp",
"https://i.ibb.co/nqDV5hMS/unnamed-27.webp",
"https://i.ibb.co/q3n9Fbgk/unnamed-28.webp",
"https://i.ibb.co/7J2WzqYW/unnamed-29.webp",
"https://i.ibb.co/5h3MtNTt/unnamed-30.webp"
]

os.makedirs('images/gallery', exist_ok=True)

for i, url in enumerate(links, 1):
    path = f'images/gallery/image-{i}.webp'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            with open(path, 'wb') as f:
                f.write(response.read())
        print(f"Downloaded {path}")
    except Exception as e:
        print(f"Failed to download {url}: {e}")
