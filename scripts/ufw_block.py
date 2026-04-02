import sys
import subprocess
import ipaddress

def is_valid_ip(ip_str):
    try:
        ipaddress.ip_address(ip_str)
        return True
    except ValueError:
        return False

def block_ip(ip_address):
    if not is_valid_ip(ip_address):
        sys.exit(1)
        
    command = ["ufw", "insert", "1", "deny", "from", ip_address]
    
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        if result.returncode == 0:
            print("BLOCKED")
            sys.exit(0)
    except subprocess.CalledProcessError:
        sys.exit(1)
    except FileNotFoundError:
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(1)
    target_ip = sys.argv[1]
    block_ip(target_ip)
