import math
import base64
import random

def isqrt(n):
    if n < 0: return -1
    return int(math.isqrt(n))

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def pollards_rho(n):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    
    x = random.randint(2, n - 1)
    y = x
    c = random.randint(1, n - 1)
    g = 1
    
    while g == 1:
        x = (pow(x, 2, n) + c) % n
        y = (pow(y, 2, n) + c) % n
        y = (pow(y, 2, n) + c) % n
        g = gcd(abs(x - y), n)
        if g == n: return None
    return g

def fermat_sniper(n, rounds=1000000):
    a = isqrt(n)
    if a * a < n: a += 1
    for i in range(rounds):
        a_val = a + i
        b2 = a_val**2 - n
        b = isqrt(b2)
        if b * b == b2:
            return a_val + b
    return None

def scout_smoothness(n, limit=30000):
    if n % 2 == 0: return 2
    if n % 3 == 0: return 3
    for i in range(5, limit + 1, 6):
        if n % i == 0: return i
        if n % (i + 2) == 0: return i + 2
    return None

def parse_input(data):
    data = data.strip()
    if data.startswith('0x'): return int(data, 16)
    if data.startswith('0b'): return int(data, 2)
    if all(c in '01' for c in data) and len(data) > 20: return int(data, 2)
    try:
        return int(data)
    except ValueError:
        try:
            return int.from_bytes(base64.b64decode(data), 'big')
        except:
            return None

def main():
    target = input("Target (Hex, Bin, Dec, B64): ")
    n = parse_input(target)
    if not n: return

    print(f"[*] Scouting {n.bit_length()} bits...")
    
    p = scout_smoothness(n)
    m = "SMOOTHNESS"
    
    if not p:
        p = fermat_sniper(n)
        m = "FERMAT"
        
    if not p:
        print("[!] Still secure. Launching Pollard's Rho...")
        p = pollards_rho(n)
        m = "POLLARDS_RHO"

    if p and p != n:
        q = n // p
        with open("scout_logs.txt", "a") as f:
            f.write(f"BITS: {n.bit_length()}\nMETHOD: {m}\nP: {p}\nQ: {q}\n---\n")
        print(f"[+] Success. Factor found via {m}.")
    else:
        print("[-] Target resisted all modules.")

if __name__ == "__main__":
    main()
