import pandas as pd

# Load validated dataset
df = pd.read_csv("datasets/support_tickets_expanded.csv")

# Select columns needed for benchmarking
benchmark_df = df[
    [
        "ticket_id",
        "ticket_text",
        "complexity",
        "privacy_level",
        "expected_summary",
        "expected_action"
    ]
].copy()

# Save benchmark dataset
benchmark_df.to_csv(
    "datasets/benchmark_dataset.csv",
    index=False
)

print("Benchmark dataset prepared successfully!")
print("Total benchmark records:", len(benchmark_df))
print("\nFirst five records:")
print(benchmark_df.head())