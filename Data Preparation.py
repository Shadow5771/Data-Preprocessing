import pandas as pd

df = pd.read_csv(r"SampleSuperstore.csv", encoding="latin1")
print("Dataset loaded successfully")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nMissing values in each column:")
print(df.isnull().sum())

df = df.drop_duplicates()
print("\nDuplicates removed")

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
print("\nDate columns converted")

df['Customer Name'] = df['Customer Name'].str.strip()
df['Segment'] = df['Segment'].str.strip()
df['Category'] = df['Category'].str.strip()
df['Sub-Category'] = df['Sub-Category'].str.strip()
df['City'] = df['City'].str.strip()
df['State'] = df['State'].str.strip()
df['Region'] = df['Region'].str.strip()
print("\nText columns cleaned")

df['Loss'] = df['Profit'] < 0
print("\nLoss column created")

df['Order Year'] = df['Order Date'].dt.year
df['Order Month'] = df['Order Date'].dt.month
print("\nNew columns added")

print("\nFinal dataset info:")
print(df.info())

df.to_csv("Superstore_Cleaned.csv", index=False)

print("\n Cleaned dataset saved as Superstore_Cleaned.csv")
