
import ollama
import psutil
import pandas as pd
import threading
import time

ticket = "My order has not arrived yet."
prompt = f"Summarize this customer support ticket in one short sentence: {ticket}"

results = []

def get_runner_memory_mb():
    total_memory = 0

    for process in psutil.process_iter(["name", "memory_info"]):
        try:
            name = process.info["name"]

            if name and "llama-server.exe" in name.lower():
                total_memory += process.info["memory_info"].rss

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    return total_memory / (1024 * 1024)


print("Starting corrected resource experiment...")

for run in range(1, 6):
    stop_sampling = threading.Event()
    memory_samples = []

    def monitor_memory():
        while not stop_sampling.is_set():
            memory_samples.append(get_runner_memory_mb())
            time.sleep(0.1)

    monitor = threading.Thread(target=monitor_memory)
    monitor.start()

    start_time = time.perf_counter()

    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}]
    )

    latency = time.perf_counter() - start_time

    stop_sampling.set()
    monitor.join()

    peak_memory = max(memory_samples) if memory_samples else 0

    results.append({
        "model": "llama3.2",
        "run": run,
        "latency_seconds": latency,
        "peak_runner_memory_mb": peak_memory
    })

    print(f"\nRun {run}")
    print("Latency:", round(latency, 3), "seconds")
    print("Peak model runner RAM:", round(peak_memory, 2), "MB")

df = pd.DataFrame(results)

df.to_csv("results/llama_resource_results.csv", index=False)

print("\nCORRECTED RESOURCE EXPERIMENT COMPLETED")
print("Average peak runner RAM:",
      round(df["peak_runner_memory_mb"].mean(), 2), "MB")
print("Saved: results/llama_resource_results.csv")
