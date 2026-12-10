import pandas as pd

# Load expanded dataset
df = pd.read_csv("datasets/support_tickets_expanded.csv")

required_columns = [
    "ticket_id",
    "ticket_text",
    "complexity",
    "privacy_level",
    "expected_summary",
    "expected_action"
]

print("DATASET VALIDATION")
print("=" * 40)

# Check required columns
print("\nChecking columns...")
assert list(df.columns) == required_columns
print("All required columns are present.")

# Check missing values
print("\nChecking missing values...")
assert df.isnull().sum().sum() == 0
print("No missing values found.")

# Check duplicate IDs
print("\nChecking duplicate IDs...")
assert df["ticket_id"].duplicated().sum() == 0
print("No duplicate ticket IDs found.")

# Check category labels
print("\nChecking category labels...")
assert set(df["complexity"]).issubset(
    {"Simple", "Moderate", "Complex"}
)
assert set(df["privacy_level"]).issubset(
    {"Low", "Medium", "High"}
)
print("Category labels are valid.")

print("\nTotal records:", len(df))
print("DATASET VALIDATION PASSED!")