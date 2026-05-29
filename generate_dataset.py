import pandas as pd
import random

data = []

# Healthy
for _ in range(300):
    data.append([
        random.randint(70, 110),
        round(random.uniform(12.0, 16.0), 1),
        random.randint(150, 200),
        "Healthy"
    ])

# Diabetes Risk
for _ in range(300):
    data.append([
        random.randint(180, 300),
        round(random.uniform(12.0, 16.0), 1),
        random.randint(150, 220),
        "Diabetes Risk"
    ])

# Anemia Risk
for _ in range(300):
    data.append([
        random.randint(70, 110),
        round(random.uniform(5.0, 10.0), 1),
        random.randint(150, 220),
        "Anemia Risk"
    ])

# Heart Disease Risk
for _ in range(300):
    data.append([
        random.randint(70, 130),
        round(random.uniform(12.0, 16.0), 1),
        random.randint(240, 350),
        "Heart Disease Risk"
    ])

# Combined Risks

# Diabetes + Heart Disease
for _ in range(150):
    data.append([
        random.randint(180, 300),
        round(random.uniform(12.0, 16.0), 1),
        random.randint(240, 350),
        "Diabetes Risk, Heart Disease Risk"
    ])

# Diabetes + Anemia
for _ in range(150):
    data.append([
        random.randint(180, 300),
        round(random.uniform(5.0, 10.0), 1),
        random.randint(150, 220),
        "Diabetes Risk, Anemia Risk"
    ])

# Anemia + Heart Disease
for _ in range(150):
    data.append([
        random.randint(70, 130),
        round(random.uniform(5.0, 10.0), 1),
        random.randint(240, 350),
        "Anemia Risk, Heart Disease Risk"
    ])

# All Three Risks
for _ in range(150):
    data.append([
        random.randint(180, 300),
        round(random.uniform(5.0, 10.0), 1),
        random.randint(240, 350),
        "Diabetes Risk, Anemia Risk, Heart Disease Risk"
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Glucose",
        "Haemoglobin",
        "Cholesterol",
        "Condition"
    ]
)

df = df.sample(frac=1).reset_index(drop=True)

df.to_csv("health_dataset.csv", index=False)

print("Dataset Created Successfully!")
print("Total Records:", len(df))