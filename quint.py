import sys
import os
import time
import json
import numpy as np

def get_quantum_density(data):
    matrix = np.outer(data, data)
    return np.abs(np.trace(matrix) / (np.sum(matrix) + 1e-9))

class Quint:
    def __init__(self, mode='PAPER', asset='BTC/USDT'):
        self.version = "v1.3.4.2"
        self.mode = mode
        self.asset = asset
        self.config = self._load_cfg()
        self.balance = float(self.config.get('initial_balance', 10000.0))
        self.risk_factor = float(self.config.get('risk', 0.1))
        self.holdings, self.is_short = 0.0, False
        self.entry_price, self.pos_size, self.trades = 0.0, 0.0, 0
        self.threshold, self.fee = 0.2501, 0.0006

    def _load_cfg(self):
        path = 'config.json'
        default = {"initial_balance": 10000.0, "risk": 0.1}
        if not os.path.exists(path):
            with open(path, 'w') as f: json.dump(default, f, indent=4)
            return default
        with open(path, 'r') as f:
            try: return json.load(f)
            except: return default

    def draw_ui(self, price, density, equity, scenario_name):
        sys.stdout.write("\033[H")
        ui = f"""
 ┌──────────────────────────────────────────────────────────┐
 │ QUINT TRADING SYSTEM {self.version:8} | MODE: {self.mode:10}    │
 ├──────────────────────────────────────────────────────────┤
 │ STATUS: {scenario_name:14} | ASSET: {self.asset:15}      │
 ├──────────────────────────────────────────────────────────┤
 │ MARKET PRICE:  ${price:12,.2f}                            │
 │ QUANT DENSITY: {density:12.4f}                            │
 ├──────────────────────────────────────────────────────────┤
 │ TOTAL EQUITY:  ${equity:12,.2f}                            │
 │ TOTAL TRADES:  {self.trades:12}                            │
 └──────────────────────────────────────────────────────────┘
        """
        sys.stdout.write(ui)
        sys.stdout.flush()

    def run(self):
        buffer = []
        price = 65000.0 if "BTC" in self.asset else 220.0
        target_price = price 
        
        scenarios = {
            "FLASH_CRASH": {"drift": -0.05, "vol": 0.04, "reversion": 0.05},
            "BULL_RUN":    {"drift": 0.03,  "vol": 0.02, "reversion": 0.02},
            "STABLE":      {"drift": 0.00,  "vol": 0.01, "reversion": 0.10}
        }
        
        mode_key = "STABLE"
        if self.mode == "SCENARIO":
            mode_key = np.random.choice(["FLASH_CRASH", "BULL_RUN"])
        
        s = scenarios[mode_key]
        os.system('cls' if os.name == 'nt' else 'clear')
        
        try:
            while True:
                gravity = s['reversion'] * (np.log(target_price / price))
                move = gravity + np.random.normal(s['drift'], s['vol'])
                price *= (1 + move)
                price = max(price, target_price * 0.1)
                price = min(price, target_price * 10)
                
                buffer.append(move + 0.5)

                if len(buffer) == 4:
                    density = get_quantum_density(np.array(buffer))
                    
                    if density > self.threshold and self.holdings == 0 and not self.is_short:
                        self.pos_size = self.balance * self.risk_factor
                        self.balance -= (self.pos_size * (1 + self.fee))
                        self.entry_price = price
                        if move > 0: self.holdings = self.pos_size / price
                        else: self.is_short = True
                        self.trades += 1
                    
                    elif self.holdings > 0 or self.is_short:
                        pnl = (price/self.entry_price-1) if not self.is_short else (self.entry_price/price-1)
                        if pnl > 0.02 or pnl < -0.01:
                            val = (self.holdings * price) if not self.is_short else (self.pos_size * (1 + pnl))
                            self.balance += val * (1 - self.fee)
                            self.holdings, self.is_short = 0, False
                            self.trades += 1

                    equity = self.balance + (self.holdings * price)
                    if self.is_short: equity = self.balance + (self.pos_size * (1 + (self.entry_price-price)/self.entry_price))
                    
                    self.draw_ui(price, density, equity, mode_key)
                    buffer = []
                time.sleep(0.05)
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else "PAPER"
    a = sys.argv[2] if len(sys.argv) > 2 else "BTC/USDT"
    Quint(mode=m, asset=a).run()
