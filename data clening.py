import pandas as pd
import numpy as np

# =========================
# 1. LOAD DATA
# =========================
df = pd.read_csv(r"F:\mini pro 2 sem\quikr_car.csv")

print("Original Data Shape:", df.shape)

# =========================
# 2. CLEAN PRICE
# =========================
# Remove 'Ask For Price'
df = df[df['Price'] != 'Ask For Price']

# Remove commas and convert
df['Price'] = df['Price'].astype(str).str.replace(',', '')
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

# =========================
# 3. CLEAN KMS DRIVEN
# =========================
df['kms_driven'] = (
    df['kms_driven']
    .astype(str)
    .str.replace(',', '')
    .str.extract('(\d+)')[0]
)

df['kms_driven'] = pd.to_numeric(df['kms_driven'], errors='coerce')

# =========================
# 4. CLEAN YEAR
# =========================
df['year'] = pd.to_numeric(df['year'], errors='coerce')

# =========================
# 5. DROP MISSING VALUES
# =========================
df = df.dropna(subset=['Price', 'kms_driven', 'year'])

# Convert to int
df[['Price', 'kms_driven', 'year']] = df[['Price', 'kms_driven', 'year']].astype(int)

# =========================
# 6. REMOVE OUTLIERS (IQR METHOD)
# =========================
def remove_outliers(column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    return df[(df[column] >= lower) & (df[column] <= upper)]

df = remove_outliers('Price')
df = remove_outliers('kms_driven')
df = remove_outliers('year')

# =========================
# 7. FINAL CHECK
# =========================
print("Cleaned Data Shape:", df.shape)
print(df.head())

# =========================
# 8. SAVE CLEAN DATA
# =========================
df.to_csv("cleaned_data.csv", index=False)

print("✅ Cleaned data saved as cleaned_data.csv")