#   /$$$$$$$$ /$$$$$$  /$$$$$$$  /$$    /$$ /$$$$$$$ 
#  | $$_____//$$__  $$| $$__  $$| $$   | $$| $$__  $$
#  | $$     | $$  \__/| $$  \ $$| $$   | $$| $$  \ $$
#  | $$$$$  | $$      | $$  | $$|  $$ / $$/| $$$$$$$/
#  | $$__/  | $$      | $$  | $$ \  $$ $$/ | $$__  $$
#  | $$     | $$    $$| $$  | $$  \  $$$/  | $$  \ $$
#  | $$     |  $$$$$$/| $$$$$$$/   \  $/   | $$  | $$
#  |__/      \______/ |_______/     \_/    |__/  |__/   
#----------------------------------------------------   
import time
import sys
import math


PHI   = (1 + math.sqrt(5)) / 2
PSI   = (1 - math.sqrt(5)) / 2
SQRT5 = math.sqrt(5)
MOD   = 1000000007

def fib_binet(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    approx = (PHI ** n - PSI ** n) / SQRT5
    exact = round(approx)
    return exact % MOD

if __name__ == "__main__":
    n = int(sys.argv[1])
    start = time.perf_counter()
    result = fib_binet(n)
    end = time.perf_counter()
    elapsed_ms = (end - start) * 1000
    print(f"{result},{elapsed_ms:.2f}")