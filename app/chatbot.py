import pickle

# Load model and encoder globally
model = pickle.load(open("model/disease_model.pkl","rb"))
encoder = pickle.load(open("model/disease_encoder.pkl","rb"))

def predict_disease_with_proba(data):
    pred = model.predict(data)
    proba = model.predict_proba(data)

    disease = encoder.inverse_transform(pred)[0]
    return disease, proba[0]
