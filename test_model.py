import joblib

model = joblib.load("health_model.pkl")

prediction = model.predict(
    [[220, 14, 180]]
)

print(prediction[0])