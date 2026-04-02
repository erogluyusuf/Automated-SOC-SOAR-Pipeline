import os
import sys
import requests

def check_ip_reputation(ip_address):
    api_key = os.environ.get("VT_API_KEY")
    if not api_key:
        sys.exit(1)

    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_address}"
    headers = {
        "accept": "application/json",
        "x-apikey": api_key
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        malicious_votes = data.get("data", {}).get("attributes", {}).get("last_analysis_stats", {}).get("malicious", 0)
        
        if malicious_votes > 0:
            print("MALICIOUS")
            sys.exit(0)
        else:
            print("CLEAN")
            sys.exit(0)
            
    except requests.exceptions.RequestException:
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)
    target_ip = sys.argv[1]
    check_ip_reputation(target_ip)
