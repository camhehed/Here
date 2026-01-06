import os
import sys
import subprocess

def draw_menu(title, options):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("┌───────────────────────────┐")
    print(f"│ {title:25} │")
    print("├───────────────────────────┤")
    for i, opt in enumerate(options, 1):
        print(f"│ {i}. {opt:22} │")
    print("└───────────────────────────┘")
    return input(" SELECT: ")

def boot():
    asset_idx = draw_menu("SELECT ASSET", ["BITCOIN (CRYPTO)", "STOCKS (S&P 500)"])
    asset = "BTC/USDT" if asset_idx == "1" else "SPY/USD"
    
    mode_idx = draw_menu("SELECT MODE", ["PAPER TRADE", "SCENARIOS", "LIVE (API)"])
    mode_map = {"1": "PAPER", "2": "SCENARIO", "3": "LIVE"}
    mode = mode_map.get(mode_idx, "PAPER")

    if not os.path.exists("quint.py"):
        print("Error: quint.py missing.")
        return

    subprocess.call([sys.executable, "quint.py", mode, asset])

if __name__ == "__main__":
    boot()
