//   /$$$$$$$$ /$$$$$$  /$$$$$$$  /$$    /$$ /$$$$$$$ 
//  | $$_____//$$__  $$| $$__  $$| $$   | $$| $$__  $$
//  | $$     | $$  \__/| $$  \ $$| $$   | $$| $$  \ $$
//  | $$$$$  | $$      | $$  | $$|  $$ / $$/| $$$$$$$/
//  | $$__/  | $$      | $$  | $$ \  $$ $$/ | $$__  $$
//  | $$     | $$    $$| $$  | $$  \  $$$/  | $$  \ $$
//  | $$     |  $$$$$$/| $$$$$$$/   \  $/   | $$  | $$
//  |__/      \______/ |_______/     \_/    |__/  |__/   
//----------------------------------------------------                                                                   
#include <iostream>
#include <chrono>
#include <cstdint>


constexpr uint64_t MOD = 1000000007;

struct matrix { uint64_t a, b, c, d; };

matrix mul(matrix m1, matrix m2) 
{
    return {
        (m1.a * m2.a + m1.b * m2.c) % MOD,
        (m1.a * m2.b + m1.b * m2.d) % MOD,
        (m1.c * m2.a + m1.d * m2.c) % MOD,
        (m1.c * m2.b + m1.d * m2.d) % MOD
    };
}

matrix pow(matrix base, int exp) 
{
    matrix result = {1, 0, 0, 1};
    while (exp > 0) {
        if (exp & 1) result = mul(result, base);
        base = mul(base, base);
        exp >>= 1;
    }
    return result;
}

uint64_t fib_matrix(int n) 
{
    if (n == 0) return 0;
    matrix base = {1, 1, 1, 0};
    matrix result = pow(base, n - 1);
    return result.a;
}

int main(int argc, char* argv[]) 
{
    if (argc != 2) {
        std::cerr << "Usage: " << argv[0] << " <n>\n";
        return 1;
    }
    int n = std::atoi(argv[1]);
    auto start = std::chrono::high_resolution_clock::now();
    uint64_t result = fib_matrix(n);
    auto end = std::chrono::high_resolution_clock::now();
    auto duration_us = std::chrono::duration_cast<std::chrono::microseconds>(end - start).count();
    double duration_ms = duration_us / 1000.0;
    std::cout << result << "," << duration_ms << std::endl;
    return 0;
}