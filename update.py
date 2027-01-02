import urllib.request
import base64

url = "https://raw." + "githubusercontent.com" + "/barry-far/V2ray-config/main/Sub1.txt"

req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
data = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")

lines = [l.strip() for l in data.splitlines() if l.strip() and not l.startswith("#")]

if lines:
    title = base64.b64encode("🛡️ RAFVPN".encode("utf-8")).decode("utf-8")
    body = base64.b64encode("\n".join(lines).encode("utf-8")).decode("utf-8")
    with open("sub.txt", "w", encoding="utf-8") as f:
        f.write(f"#profile-title: base64:{title}\n")
        f.write("#profile-update-interval: 6\n")
        f.write(body + "\n")
