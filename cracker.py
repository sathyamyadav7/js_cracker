import os
import re
import sys
import requests
from pathlib import Path
from urllib.parse import urlparse
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# === Banner ===
print(f"""{Fore.GREEN}
 ██████╗ ██████╗  █████╗  ██████╗██╗  ██╗███████╗██████╗ 
██╔════╝ ██╔══██╗██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗
██║      ██████╔╝███████║██║     █████╔╝ █████╗  ██████╔╝
██║      ██╔══██╗██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗     
╚██████╗ ██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║   
 ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝    
                      🕵️‍♂️  {Style.BRIGHT}CRACKER{Style.RESET_ALL}
""")

# === Input Check ===
if len(sys.argv) < 2:
    print(f"{Fore.RED}[-] Usage: python cracker.py <url_or_file.txt>")
    sys.exit(1)

INPUT = sys.argv[1]
TMP_DIR = "js_cracker_temp"
RESULTS = "js_cracker_results.txt"

os.makedirs(TMP_DIR, exist_ok=True)
Path(RESULTS).unlink(missing_ok=True)

print(f"{Fore.GREEN}[+] Starting Scan...")
print(f"[+] Input: {Style.BRIGHT}{INPUT}{Style.RESET_ALL}")

# === Patterns (including session tokens & credentials) ===
PATTERNS = [
    r'api[_-]?key["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{16,}',
    r'access[_-]?token["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{16,}',
    r'refresh[_-]?token["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{16,}',
    r'auth[_-]?token["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{16,}',
    r'secret[_-]?key["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{16,}',
    r'client[_-]?secret["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{16,}',
    r'csrf[_-]?token["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{10,}',
    r'github[_-]?token["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_]{16,}',
    r'session[_-]?token["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_=]{16,}',
    r'session[_-]?id["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_=]{10,}',
    r'login[_-]?token["\'"]?\s*[:=]\s*["\'"]?[A-Za-z0-9\-_=]{10,}',
    r'basic[_-]?auth["\'"]?\s*[:=]\s*["\'"]?.+',
    r'bearer\s+[A-Za-z0-9\-_\.=]{10,}',
    r'credentials\s*[:=]\s*["\']?[^"\']+',
    r'["\']?password["\']?\s*[:=]\s*["\']?[^"\']{4,}',
    r'client[_-]?id\s*[:=]\s*["\']?[A-Za-z0-9\-_:]{6,}',
    r'[a-zA-Z0-9._%+-]+@outlook\.com',
    r'[a-zA-Z0-9._%+-]+@admin\.[a-zA-Z]+',
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    r'\/(admin|hidden|dashboard|private|config|secrets)[^"\' >)]*',
]

# === Scan Function ===
def scan_js_url(url):
    try:
        filename = os.path.basename(urlparse(url).path.split('?')[0]) or "downloaded.js"
        filepath = os.path.join(TMP_DIR, filename)
        print(f"{Fore.YELLOW}[*] Downloading: {url}")

        response = requests.get(url, timeout=10)
        response.raise_for_status()
        content = response.text

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        matched = False
        for pattern in PATTERNS:
            found = re.findall(pattern, content, re.IGNORECASE)
            if found:
                matched = True
                for match in found:
                    print(f"{Fore.GREEN}[+] Found: {Style.BRIGHT}{match}")
                    with open(RESULTS, "a", encoding="utf-8") as f:
                        f.write(f"[URL: {url}] {match}\n")

        if not matched:
            print(f"{Fore.RED}[!] No sensitive data found in: {url}")

    except Exception as e:
        print(f"{Fore.RED}[!] Failed to process {url}: {e}")

# === Handle Input ===
if os.path.isfile(INPUT):
    with open(INPUT, "r") as file:
        for line in file:
            url = line.strip()
            if url:
                scan_js_url(url)
elif INPUT.startswith("http://") or INPUT.startswith("https://"):
    scan_js_url(INPUT)
else:
    print(f"{Fore.RED}[-] Invalid input. Must be a file or a valid URL.")
    sys.exit(1)

print(f"{Fore.GREEN}[✓] Done. Results in {Style.BRIGHT}{RESULTS}{Style.RESET_ALL}")
