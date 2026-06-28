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

uint64_t fibIterative(int n) 
{
    if (n == 0) return 0;
    if (n == 1) return 1;
    uint64_t prev2 = 0, prev1 = 1, current;
    for (int i = 2; i <= n; ++i) {
        current = (prev1 + prev2) % MOD;
        prev2 = prev1;
        prev1 = current;
    }
    return prev1;
}

int main(int argc, char* argv[]) 
{
    if (argc != 2) {
        std::cerr << "Usage: " << argv[0] << " <n>\n";
        return 1;
    }
    int n = std::atoi(argv[1]);
    auto start = std::chrono::high_resolution_clock::now();
    uint64_t result = fibIterative(n);
    auto end = std::chrono::high_resolution_clock::now();
    auto duration_us = std::chrono::duration_cast<std::chrono::microseconds>(end - start).count();
    double duration_ms = duration_us / 1000.0;
    std::cout << result << "," << duration_ms << std::endl;
    return 0;
}