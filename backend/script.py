import pandas as pd
df = pd.read_csv("/Users/ogbonnachidoziealexander/Desktop/ AI scam detector/backend/urls.csv")
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)
print(df.head())
print(df.columns)
print(df.shape)
print(df['label'].value_counts())