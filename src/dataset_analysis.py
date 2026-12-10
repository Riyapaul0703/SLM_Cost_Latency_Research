import pandas as pd

# Load the dataset
df = pd.read_csv("datasets/support_tickets.csv")

print("CUSTOMER SUPPORT DATASET ANALYSIS")
print("=" * 40)

# Display dataset information
print("\nDataset shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

# Complexity analysis
print("\nComplexity Distribution:")
print(df["complexity"].value_counts())

# Privacy analysis
print("\nPrivacy Distribution:")
print(df["privacy_level"].value_counts())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset analysis completed!")