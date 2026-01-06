import urllib.request

url = "https://setup.rbxcdn.com/version-f8f53a67efca4c34-RobloxPlayerBeta.exe"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1'
}

print("[*] Contacting Roblox CDN...")
try:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as response:
        with open("RobloxPlayerBeta.exe", "wb") as f:
            f.write(response.read())
    print("[+] Download Complete: RobloxPlayerBeta.exe")
except Exception as e:
    print(f"[-] Failed: {e}")
