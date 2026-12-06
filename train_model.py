import pandas as pd
import joblib
from urllib.parse import urlparse
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("templates/dataset/phishing.csv")

def extract_features(url):
    return [
        len(url),
        url.count("."),
        url.count("-"),
        url.count("@"),
        url.count("https"),
        sum(c.isdigit() for c in url),
        sum(word in url.lower() for word in
            ["login", "verify", "update", "password", "bank", "secure"])
    ]

X = [extract_features(url) for url in data["url"]]
y = data["label"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, "phishing_model.pkl")

print("ML Model trained successfully!")