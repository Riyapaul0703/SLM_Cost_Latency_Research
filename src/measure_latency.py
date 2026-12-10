
import ollama
import pandas as pd
import time

ticket = "My order has not arrived yet."

prompt = f"""
Summarize this customer support ticket
in one short sentence:

{ticket}
"""

results = []

print("Starting detailed performance experiment...")

for i in range(5):
    start_time = time.perf_counter()

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    end_time = time.perf_counter()

    data = response.model_dump()

    wall_latency = end_time - start_time
    total_duration = data["total_duration"] / 1e9
    load_duration = data["load_duration"] / 1e9
    prompt_duration = data["prompt_eval_duration"] / 1e9
    generation_duration = data["eval_duration"] / 1e9

    prompt_tokens = data["prompt_eval_count"]
    generated_tokens = data["eval_count"]

    tokens_per_second = (
        generated_tokens / generation_duration
        if generation_duration > 0 else 0
    )

    results.append({
        "model": "llama3.2",
        "run": i + 1,
        "wall_latency_seconds": wall_latency,
        "total_duration_seconds": total_duration,
        "load_duration_seconds": load_duration,
        "prompt_duration_seconds": prompt_duration,
        "generation_duration_seconds": generation_duration,
        "prompt_tokens": prompt_tokens,
        "generated_tokens": generated_tokens,
        "tokens_per_second": tokens_per_second
    })

    print(f"\nRun {i + 1}")
    print("Wall latency:", round(wall_latency, 3), "seconds")
    print("Ollama total time:", round(total_duration, 3), "seconds")
    print("Generated tokens:", generated_tokens)
    print("Tokens per second:", round(tokens_per_second, 2))

df = pd.DataFrame(results)

df.to_csv(
    "results/llama_detailed_results.csv",
    index=False
)

print("\nDETAILED EXPERIMENT COMPLETED")
print("Average wall latency:",
      round(df["wall_latency_seconds"].mean(), 3), "seconds")
print("Average generation speed:",
      round(df["tokens_per_second"].mean(), 2), "tokens/second")
print("Saved: results/llama_detailed_results.csv")
