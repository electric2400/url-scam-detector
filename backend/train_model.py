import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("/Users/ogbonnachidoziealexander/Desktop/ AI scam detector/backend/urls.csv")

df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

def extract_features(url):
    return [
        len(url),
        url.count('.'),
        int("https" in url),
        int("login" in url),
        int("verify" in url),
        int("secure" in url)
    ]

X = df['URL'].apply(extract_features).tolist()
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print("Model Accuracy:", accuracy)

joblib.dump(model, "model.pkl")

model = joblib.load("model.pkl")

print("Model saved as model.pkl")

