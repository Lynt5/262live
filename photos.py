"""Run once on your laptop: python photos.py
Copies every photo from the old 262livepub.com site into static/photos and points menu.js at the copies."""
import re
import urllib.request
from pathlib import Path

root = Path(__file__).parent / "static"
out = root / "photos"
out.mkdir(exist_ok=True)
js = root / "menu.js"
text = js.read_text("utf-8")
for url in sorted(set(re.findall(r"https://262livepub\.com/storage/[^\"]+", text))):
    name = url.rsplit("/", 1)[1]
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=30).read()
    except OSError as e:
        print("FAILED", url, e)
        continue
    (out / name).write_bytes(data)
    text = text.replace(url, "/photos/" + name)
    print("ok", name, len(data) // 1024, "KB")
js.write_text(text, "utf-8")
