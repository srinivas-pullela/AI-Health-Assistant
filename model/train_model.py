import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load data
data = pd.read_csv("data/symptoms_dataset.csv")

# Drop unused column
data = data.drop("Outcome Variable", axis=1)

# Convert Yes/No to 1/0
binary_cols = ["Fever","Cough","Fatigue","Difficulty Breathing"]
for col in binary_cols:
    data[col] = data[col].map({"Yes":1,"No":0})

# Separate encoders
gender_enc = LabelEncoder()
bp_enc = LabelEncoder()
chol_enc = LabelEncoder()
disease_enc = LabelEncoder()

# Encode features
data["Gender"] = gender_enc.fit_transform(data["Gender"])
data["Blood Pressure"] = bp_enc.fit_transform(data["Blood Pressure"])
data["Cholesterol Level"] = chol_enc.fit_transform(data["Cholesterol Level"])

# Encode target
data["Disease"] = disease_enc.fit_transform(data["Disease"])

# Split X and Y
X = data.drop("Disease", axis=1)
y = data["Disease"]

# Train model
model = RandomForestClassifier(n_estimators=300)
model.fit(X,y)

# Save everything
pickle.dump(model, open("model/disease_model.pkl","wb"))
pickle.dump(disease_enc, open("model/disease_encoder.pkl","wb"))

print("Model and encoder saved!")
