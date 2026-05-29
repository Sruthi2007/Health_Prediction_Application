import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load Dataset

df = pd.read_csv("health_dataset.csv")

# Features

X = df[
    [
        "Glucose",
        "Haemoglobin",
        "Cholesterol"
    ]
]

# Target

y = df["Condition"]

# Split Data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Test Accuracy

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Save Model

joblib.dump(
    model,
    "health_model.pkl"
)

print("Model Saved Successfully!")