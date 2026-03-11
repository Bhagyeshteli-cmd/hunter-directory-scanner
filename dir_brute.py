import requests
from concurrent.futures import ThreadPoolExecutor

# Colors
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
END = "\033[0m"

print(f"""
{CYAN}
=========================================
        HUNTER Directory Scanner
        Elite Bug Bounty Tool
=========================================
{END}
""")

target = input("Enter target URL: ")
wordlist = input("Enter wordlist file: ")

extensions = ["", ".php", ".html", ".bak", ".txt", ".json"]

found = []

with open(wordlist,"r") as f:
    words = f.read().splitlines()

total = len(words) * len(extensions)
counter = 0

print(f"\n{YELLOW}[+] Starting scan...{END}\n")


def scan(word):

    global counter

    for ext in extensions:

        url = f"{target}/{word}{ext}"

        try:

            r = requests.get(url,timeout=3)

            counter += 1
            print(f"{CYAN}[{counter}/{total}] Checking {url}{END}")

            if r.status_code == 200:

                print(f"{GREEN}[200 FOUND]{END} {url}")
                found.append(url)

            elif r.status_code == 403:

                print(f"{RED}[403 FORBIDDEN]{END} {url}")

        except:
            pass


with ThreadPoolExecutor(max_workers=40) as executor:
    executor.map(scan,words)

print(f"\n{YELLOW}[+] Scan completed.{END}")

# Save results
if found:

    with open("results.txt","w") as f:
        for url in found:
            f.write(url+"\n")

    print(f"{GREEN}[+] Results saved in results.txt{END}")

    # HTML report
    with open("report.html","w") as r:

        r.write("<h1>HUNTER Directory Scan Report</h1>")

        for url in found:
            r.write(f"<p>{url}</p>")

    print(f"{GREEN}[+] HTML report generated: report.html{END}")

else:

    print(f"{RED}[-] No directories found.{END}")
