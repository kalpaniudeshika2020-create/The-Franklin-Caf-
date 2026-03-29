import urllib.request
import re
import json

urls = [
    "https://ibb.co/0RLkVVns",
    "https://ibb.co/xK5PSMkW",
    "https://ibb.co/G30MVkNg",
    "https://ibb.co/Xf92C9BD",
    "https://ibb.co/XdsXND5",
    "https://ibb.co/TDTv8Fmn",
    "https://ibb.co/F4g4c7LM",
    "https://ibb.co/wFtnG6C3",
    "https://ibb.co/5xFVnbbg",
    "https://ibb.co/zWGjGQHh",
    "https://ibb.co/WpsFnTMq",
    "https://ibb.co/KcthW0p5",
    "https://ibb.co/BVVfkZHF",
    "https://ibb.co/k2CgVT1Z",
    "https://ibb.co/Nn9XTk0Y",
    "https://ibb.co/hxfvcc3q",
    "https://ibb.co/jvh49JKL",
    "https://ibb.co/QjQkpQQP",
    "https://ibb.co/hFfXS9kn",
    "https://ibb.co/rG1zH8DS",
    "https://ibb.co/VWns6XZ2",
    "https://ibb.co/xKcpz0h5",
    "https://ibb.co/GmGgQ9k",
    "https://ibb.co/0RyYYDmH",
    "https://ibb.co/mr4zvfcS",
    "https://ibb.co/m5bCKGLf",
    "https://ibb.co/hFm0PF70",
    "https://ibb.co/PG2BXQH1",
    "https://ibb.co/tMHdwnT4",
    "https://ibb.co/q3XwsQxj",
    "https://ibb.co/3508LtmH",
    "https://ibb.co/9kv23R4s",
    "https://ibb.co/4ZPTfHmT",
    "https://ibb.co/r2h7TCkT"
]

deduped = list(dict.fromkeys(urls))
results = []
for url in deduped:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            html = response.read().decode('utf-8')
            match = re.search(r'<meta property="og:image" content="([^"]+)"', html)
            if match:
                results.append(match.group(1))
    except Exception as e:
        pass

print(json.dumps(results))
