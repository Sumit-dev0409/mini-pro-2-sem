import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

# =========================
# LOAD & CLEAN DATA
# =========================
data = pd.read_csv("quikr_car.csv")

data = data[data['Price'] != 'Ask For Price']

data['Price'] = data['Price'].astype(str).str.replace(',', '')
data['Price'] = pd.to_numeric(data['Price'], errors='coerce')

data['kms_driven'] = (
    data['kms_driven']
    .astype(str)
    .str.replace(',', '')
    .str.extract(r'(\d+)')[0]
)
data['kms_driven'] = pd.to_numeric(data['kms_driven'], errors='coerce')

data['year'] = pd.to_numeric(data['year'], errors='coerce')

# Extract company & model
data['company'] = data['name'].str.split().str[0]
data['model'] = data['name'].str.split().str[1]

data = data[['company', 'model', 'year', 'kms_driven', 'Price']].dropna()
data[['Price','kms_driven','year']] = data[['Price','kms_driven','year']].astype(int)

# =========================
# ENCODING
# =========================
encoded_data = pd.get_dummies(data, columns=['company', 'model'], drop_first=True)

X = encoded_data.drop('Price', axis=1)
y = encoded_data['Price']

# =========================
# TRAIN MODEL
# =========================
model = LinearRegression()
model.fit(X, y)

# =========================
# FUNCTIONS
# =========================
def predict_price(company, model_name, year, kms):
    input_data = dict.fromkeys(X.columns, 0)

    input_data['year'] = year
    input_data['kms_driven'] = kms

    if f'company_{company}' in input_data:
        input_data[f'company_{company}'] = 1

    if f'model_{model_name}' in input_data:
        input_data[f'model_{model_name}'] = 1

    input_df = pd.DataFrame([input_data])

    return int(model.predict(input_df)[0])


def get_companies():
    return sorted(data['company'].unique())


def get_models(company):
    return sorted(data[data['company'] == company]['model'].unique())