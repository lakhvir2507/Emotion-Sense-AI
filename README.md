# EmotionSense AI

A Machine Learning-based **Emotion Detection Web App** that predicts human emotions from text using NLP techniques.

---

## 🚀 Features

* 🔍 Detect emotions from user input text
* ⚡ Real-time prediction using trained ML model
* 🧠 Built using TF-IDF + Logistic Regression
* 🎨 Interactive UI with Streamlit
* 😊 Emoji-based output for better visualization

---

## 🛠️ Tech Stack

* Python 🐍
* Streamlit
* Scikit-learn
* Joblib
* NLP (TF-IDF Vectorization)

---

## 📂 Project Structure

```
├── app.py                # Streamlit app
├── model.pkl            # Trained model
├── vectorizer.pkl       # TF-IDF vectorizer
├── labels.pkl           # Label mapping
├── requirements.txt     # Dependencies
└── README.md
```

---

## ▶️ How to Run Locally

1. Clone the repository

```
git clone https://github.com/your-username/EmotionSense-AI.git
cd EmotionSense-AI
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the app

```
streamlit run app.py
```

---

## 🌐 Live Demo

👉

---


## 🧠 How It Works

1. User inputs text
2. Text is cleaned (lowercase, remove symbols, etc.)
3. TF-IDF converts text → numerical features
4. Logistic Regression predicts emotion
5. Output displayed with emoji

---

## 📌 Example

Input:

```
I am feeling very happy today!
```

Output:

```
😊 JOY
```

---

## 🤝 Contributing

Feel free to fork this repo and improve it.

---

## ⭐ Show Support

Give a ⭐ if you like this project!
