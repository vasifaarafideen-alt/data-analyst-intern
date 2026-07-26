import pandas as pd

# Load dataset
df = pd.read_csv("Netflix_Movies_and_TV_Shows.csv")

print("Original Shape:", df.shape)

# Check missing values
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df = df.fillna("Unknown")

# Convert column names to lowercase
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Save cleaned dataset
df.to_csv("cleaned_netflix.csv", index=False)

print("Cleaning completed successfully!")
print("Cleaned dataset saved as cleaned_netflix.csv")