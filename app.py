import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page title
st.title("College / Company AI Chatbot")

# Load data
data = pd.read_csv("data.csv")
questions = data["question"].tolist()
answers = data["answer"].tolist()

# Vectorize questions
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

def chatbot_response(user_input):
    user_vector = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vector, question_vectors)
    best_match_index = similarity.argmax()

    if similarity[0][best_match_index] < 0.2:
        return "Sorry, I don't understand your question."
    else:
        return answers[best_match_index]

# User input
user_input = st.text_input("Ask your question:")

# Button click
if st.button("Get Answer"):
    if user_input.strip() == "":
        st.warning("Please enter a question.")
    else:
        response = chatbot_response(user_input)
        st.success(response)
