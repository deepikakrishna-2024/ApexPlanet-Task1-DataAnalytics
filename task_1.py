import pandas as pd

# Read Excel file
df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx")

print(df.head())


print("\nDataset Info:")
print(df.info())

print("\nShape of Dataset:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print(df[df["Age"].isnull()])

print(df[df["City"].isnull()])

pd.set_option('display.max_columns', None)

print(df[df["Age"].isnull()])

# Fill missing Age with median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing City with mode
df["City"] = df["City"].fillna(df["City"].mode()[0])

# Check again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Check duplicate rows
duplicates = df.duplicated().sum()

print("\nNumber of Duplicate Rows:")
print(duplicates)

# Remove duplicate rows
df = df.drop_duplicates()

print("\nDuplicate Rows After Removal:")
print(df.duplicated().sum())

# Save cleaned dataset
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("Cleaned dataset saved successfully!")