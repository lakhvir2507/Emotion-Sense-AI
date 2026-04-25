import streamlit as st
import joblib
import string

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")
labels = joblib.load("labels.pkl")


reverse_labels = {v: k for k, v in labels.items()}


def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = ''.join([i for i in text if not i.isdigit()])
    text = ''.join([i for i in text if i.isascii()])
    return text


st.title("Emotion Detection App")
st.write("Enter a sentence and detect its emotion")

user_input = st.text_area("Enter text here:")

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter some text")
    else:
        cleaned = clean_text(user_input)
        vectorized = vectorizer.transform([cleaned])
        prediction = model.predict(vectorized)[0]
        
        emotion = reverse_labels[prediction]
        
        emotion_emoji = {
            "joy": "😊",
            "sadness": "😢",
            "anger": "😡",
            "fear": "😨",
            "love": "❤️",
            "surprise": "😲"
        }

        emoji = emotion_emoji.get(emotion, "")
        
        st.success(f"Predicted Emotion: **{emotion.upper()}** {emoji}")
        
