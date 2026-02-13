# 🩺 AI Health Assistant

### Disease Prediction Using AI & Machine Learning

---

## 📌 Project Overview

AI Health Assistant is a machine learning–based web application that predicts possible diseases based on user symptoms and basic health details. The goal is to provide early health awareness and encourage users to seek medical advice when necessary.

This system is **not a replacement for doctors**, but a supportive tool for preliminary health insights.

---

## 🎯 Features

✅ Disease prediction using Machine Learning
✅ User-friendly Streamlit interface
✅ Symptom-based prediction
✅ Probability charts visualization
✅ Health tips for users
✅ Fast and lightweight web app
✅ Easy to use and accessible

---

## 🧠 Technologies Used

* Python
* Machine Learning (Scikit-learn)
* Streamlit (Frontend & Deployment)
* Pandas & NumPy (Data Processing)
* Plotly / Matplotlib (Charts & Visualization)

---

## 📂 Project Structure

```
AI_Health_Chatbot/
│
├── data/
│   └── symptoms_dataset.csv
│
├── model/
│   └── disease_model.pkl
│
├── app/
│   ├── chatbot.py
│   └── utils.py
│
├── ui/
│   ├── header.py
│   ├── styles.py
│   ├── inputs.py
│   └── charts.py
│
├── train_model.py
├── main.py
└── README.md
```

---

## ⚙️ How It Works

1. User enters health details (age, gender, BP, cholesterol).
2. User selects symptoms (fever, cough, fatigue, breathing issues).
3. Data is encoded and sent to ML model.
4. Model predicts possible disease.
5. Results shown with probability charts.

---

## 📊 Machine Learning Model

* Algorithm: Random Forest Classifier
* Training Data: Symptom-based dataset
* Evaluation: Accuracy & probability scores
* Output: Predicted disease with confidence

---

## 🚀 Installation & Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/AI_Health_Assistant.git
cd AI_Health_Assistant
```

---

### Step 2: Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

---

### Step 3: Install Requirements

```bash
pip install pandas numpy scikit-learn streamlit plotly
```

---

### Step 4: Train Model (Optional)

```bash
python train_model.py
```

---

### Step 5: Run Application

```bash
streamlit run main.py
```

---

## 🧪 Example Input

| Age | Gender | Fever | Cough |
| --- | ------ | ----- | ----- |
| 25  | Male   | Yes   | Yes   |

➡ Output: Predicted Disease + Probability Chart

---

## ⚠️ Disclaimer

This project is for **educational purposes only**.
It does not provide medical diagnosis.
Always consult a doctor for medical advice.

---

## 🚀 Future Scope

* Integration with wearable devices
* Real-time health monitoring
* Mobile app development
* Multilingual support
* Doctor consultation feature

---

## 👨‍💻 Author

**Srinivas P**
CSE Student 
AI & ML Enthusiast

---

## 📚 References

* Scikit-learn Documentation
* Streamlit Documentation
* Kaggle Medical Datasets
* WHO Health Resources

---

## ⭐ Support

If you like this project:

🌟 Star the repository
🍴 Fork it
📢 Share it

Just tell 👍
