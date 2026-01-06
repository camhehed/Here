import sys, os, numpy as np, secrets

BS = 1048576
KEY_PATH = "cache_db.bin"

def _wipe(p):
    if not os.path.exists(p): return
    s = os.path.getsize(p)
    t = p
    for _ in range(3):
        n = os.path.join(os.path.dirname(p), secrets.token_hex(4))
        os.rename(t, n)
        t = n
    with open(t, "ba+", buffering=0) as f:
        f.write(np.random.bytes(s))
        f.seek(0)
        f.write(np.zeros(s, dtype=np.uint8).tobytes())
    os.remove(t)

def execute(src, mode='e'):
    if not os.path.exists(KEY_PATH): sys.exit(1)
        
    k = np.fromfile(KEY_PATH, dtype=np.uint8)
    k_l = len(k)
    f_sz = os.path.getsize(src)
    
    p_sz = (f_sz - 64) if mode == 'd' else f_sz
    ptr = int(np.sum(k[:1000]) + p_sz) % k_l
    
    out = src + ".qvault" if mode == 'e' else src.replace(".qvault", ".decrypted")
    
    with open(src, 'rb') as f_in, open(out, 'wb') as f_out:
        if mode == 'e': f_out.write(np.random.bytes(64))
        else: f_in.seek(64)

        while (chunk := f_in.read(BS)):
            d = np.frombuffer(chunk, dtype=np.uint8).copy()
            sk = np.take(k, np.arange(ptr, ptr + len(d)), mode='wrap')
            r = (k[ptr % k_l] % 7) + 1
            ptr = (ptr + len(d)) % k_l
            
            if mode == 'd':
                tmp = ((d >> r) | (d << (8 - r))) & 0xFF
                res = np.bitwise_xor(tmp, sk)
            else:
                tmp = np.bitwise_xor(d, sk)
                res = ((tmp << r) | (tmp >> (8 - r))) & 0xFF
            
            f_out.write(res.astype(np.uint8).tobytes())

    if mode == 'e': _wipe(src)

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(0)
    execute(sys.argv[2], sys.argv[1])
