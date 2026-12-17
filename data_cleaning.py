
import pandas as pd

# Sample dataset
data = {
    "Name": [" Sushma ", "Ravi", "Ashok", "Ravi", None],
    "Age": [21, 22, None, 22, 24],
    "City": ["Hyderabad", "Warangal", "Hyderabad", "Warangal", None]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Remove duplicate records
df = df.drop_duplicates()

# Remove extra spaces
df["Name"] = df["Name"].str.strip()
df["City"] = df["City"].str.strip()

# Fill missing values
df["Name"] = df["Name"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["City"] = df["City"].fillna("Unknown")

print("\nCleaned Data:")
print(df)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nData cleaning completed successfully!")
