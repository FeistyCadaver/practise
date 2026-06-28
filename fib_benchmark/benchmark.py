#   /$$$$$$$$ /$$$$$$  /$$$$$$$  /$$    /$$ /$$$$$$$ 
#  | $$_____//$$__  $$| $$__  $$| $$   | $$| $$__  $$
#  | $$     | $$  \__/| $$  \ $$| $$   | $$| $$  \ $$
#  | $$$$$  | $$      | $$  | $$|  $$ / $$/| $$$$$$$/
#  | $$__/  | $$      | $$  | $$ \  $$ $$/ | $$__  $$
#  | $$     | $$    $$| $$  | $$  \  $$$/  | $$  \ $$
#  | $$     |  $$$$$$/| $$$$$$$/   \  $/   | $$  | $$
#  |__/      \______/ |_______/     \_/    |__/  |__/   
#----------------------------------------------------  
import subprocess
import csv
import os
import time
import psutil

N_VALUES = [10, 100, 1000, 10_000, 100_000, 1_000_000, 10_000_000]
REPEAT = 100
ALGORITHMS = ["iterative", "matrix", "binet"]
LANGUAGES = {
    "cpp": "./cpp/{}",
    "python": "python3 ./python/{}.py",
}

os.makedirs("results", exist_ok=True)

for lang, cmd_template in LANGUAGES.items():
    for algo in ALGORITHMS:
        csv_path = f"results/{lang}_{algo}.csv"
        with open(csv_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["n", "result", "time_ms", "cpu_percent", "ram_mb"])

            for n in N_VALUES:
                if algo == "binet" and n > 1000:
                    writer.writerow([n, "N/A", "N/A", "N/A", "N/A"])
                    print(f"[{lang}/{algo}] n={n}: SKIPPED")
                    continue

                cmd = cmd_template.format(algo).split()
                cmd.append(str(n))

                cpu_samples = []
                ram_samples = []
                time_start = time.perf_counter()

                for _ in range(REPEAT):
                    proc = subprocess.Popen(
                        cmd,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        text=True
                    )
                    try:
                        ps_proc = psutil.Process(proc.pid)
                        cpu_samples.append(ps_proc.cpu_percent(interval=None))
                        ram_samples.append(ps_proc.memory_info().rss / 1024 / 1024)
                    except:
                        pass
                    proc.wait()

                time_end = time.perf_counter()
                avg_time_ms = ((time_end - time_start) / REPEAT) * 1000
                avg_cpu = sum(cpu_samples) / len(cpu_samples) if cpu_samples else 0
                max_ram = max(ram_samples) if ram_samples else 0

                # Результат берём из последнего запуска
                proc = subprocess.run(cmd, capture_output=True, text=True)
                output = proc.stdout.strip()
                if "," in output:
                    result = output.split(",")[0]
                else:
                    result = "ERROR"

                writer.writerow([n, result, f"{avg_time_ms:.4f}", f"{avg_cpu:.1f}", f"{max_ram:.2f}"])
                print(f"[{lang}/{algo}] n={n}: time={avg_time_ms:.4f} ms, cpu={avg_cpu:.1f}%, ram={max_ram:.2f} MB")

print("\nDone. Results saved to results/")