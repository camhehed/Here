import os
import math

def get_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def extract_keys_from_file(file_path):
    keys = []
    if not os.path.exists(file_path):
        return keys
    try:
        with open(file_path, "rb") as f:
            data = f.read()
            marker = b"\x30\x82\x01\x0A"
            start = 0
            while True:
                idx = data.find(marker, start)
                if idx == -1: break
                key_hex = data[idx+4:idx+260].hex()
                if len(key_hex) == 512:
                    keys.append(int(key_hex, 16))
                start = idx + 1
    except:
        pass
    return keys

def run_deep_scout(target_hex):
    target_n = int(target_hex, 16)
    roblox_path = os.path.expandvars(r"%LOCALAPPDATA%\Roblox\Versions")
    found_moduli = []

    for root, dirs, files in os.walk(roblox_path):
        for file in files:
            if file.endswith(".exe") or file.endswith(".dll"):
                found_moduli.extend(extract_keys_from_file(os.path.join(root, file)))

    unique_moduli = list(set(found_moduli))
    print(f"[*] Scouted {len(unique_moduli)} unique keys from local files.")

    with open("scout_logs.txt", "a") as log:
        for other_n in unique_moduli:
            if target_n == other_n: continue
            common = get_gcd(target_n, other_n)
            if 1 < common < target_n:
                res = f"[HIT] Shared Factor Found: {common}\n"
                print(res)
                log.write(res)
                return

        for i in range(2, 30001):
            if target_n % i == 0:
                res = f"[SUCCESS] Small factor found: {i}\n"
                print(res)
                log.write(res)
                return

    print("Deep Scout finished. No overlaps found in local versions.")

target = "0xB24374C1DBAE5F8CFB01F3BB14A509CCE18935E91C4D5FE9A30E83808261BB253E9F7AE0BE655DA94149195B5A616674683EB41FA8607F5F5612B80B35AE9A2DFF3C48FA7B3E12A2ADF16F55BE13373968A0EF9B3D40959EB9A616629A1C1A20CEB624FCF2CD7FB796E1883E60AF8C2004A604DA5083DB99611D068D0148DBD5D32FFD0DFB90C4421763AB67BAB23C3254529693920E1AE501B81E6694978CE94F59C8F67C36B3EB3AC15656B78DEC43A1451D8BF8664D0DB6AD6F2039126C7AA2FD53C098173C0B8B50C7C6CD2BE26993CBA7C2665CA8F2B77CBC17C8A5F0E534D343D2D73B21A20D65BF9053617371E5CE36CCAA532910F57968B73387483D"
run_deep_scout(target)
