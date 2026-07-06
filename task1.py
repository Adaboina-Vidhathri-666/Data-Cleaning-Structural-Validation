import pandas as pd

# Read dataset
df = pd.read_csv("dataset.csv")

print("Original Dataset:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Email"] = df["Email"].fillna("unknown@gmail.com")
df["Phone"] = df["Phone"].fillna("Not Available")
df["City"] = df["City"].fillna("Unknown")

# Remove extra spaces
df["Name"] = df["Name"].str.strip()

# Standardize names
df["Name"] = df["Name"].str.title()

# Convert emails to lowercase
df["Email"] = df["Email"].str.lower()

# Convert dates to one format
df["Join_Date"] = pd.to_datetime(
    df["Join_Date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

df["Join_Date"] = df["Join_Date"].dt.strftime("%Y-%m-%d")

# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nCleaned Dataset:")
print(df)

print("\nData cleaning completed successfully!")