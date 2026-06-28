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
#include <cmath>
#include <cstdint>


constexpr long double PHI   = 1.6180339887498948482L;
constexpr long double PSI   = -0.6180339887498948482L;
constexpr long double SQRT5 = 2.2360679774997896964L;
constexpr uint64_t   MOD   = 1000000007;

uint64_t fibBinet(int n) {
    if (n == 0) return 0;
    if (n == 1) return 1;
    long double approx = (powl(PHI, n) - powl(PSI, n)) / SQRT5;
    uint64_t exact = static_cast<uint64_t>(roundl(approx));
    return exact % MOD;
}

int main(int argc, char* argv[]) 
{
    if (argc != 2) {
        std::cerr << "Usage: " << argv[0] << " <n>\n";
        return 1;
    }
    int n = std::atoi(argv[1]);
    auto start = std::chrono::high_resolution_clock::now();
    uint64_t result = fibBinet(n);
    auto end = std::chrono::high_resolution_clock::now();
    auto duration_us = std::chrono::duration_cast<std::chrono::microseconds>(end - start).count();
    double duration_ms = duration_us / 1000.0;
    std::cout << result << "," << duration_ms << std::endl;
    return 0;
}