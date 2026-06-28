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


MOD = 1000000007

def mat_mul(A, B):
    return [
        [(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD,
         (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD],
        [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD,
         (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD]
    ]

def mat_pow(base, exp):
    result = [[1, 0], [0, 1]]
    while exp > 0:
        if exp & 1:
            result = mat_mul(result, base)
        base = mat_mul(base, base)
        exp >>= 1
    return result

def fib_matrix(n: int) -> int:
    if n == 0:
        return 0
    base = [[1, 1], [1, 0]]
    result = mat_pow(base, n - 1)
    return result[0][0]

if __name__ == "__main__":
    n = int(sys.argv[1])
    start = time.perf_counter()
    result = fib_matrix(n)
    end = time.perf_counter()
    elapsed_ms = (end - start) * 1000
    print(f"{result},{elapsed_ms:.2f}")