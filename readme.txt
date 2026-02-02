AI-Based College / Company Chatbot using NLP
📌 Project Overview

This project is an AI-based chatbot developed using Python and Natural Language Processing (NLP).
The chatbot answers user queries related to college/company information such as courses, admissions, placements, facilities, and contact details.

The chatbot works by comparing the user’s question with predefined FAQs and returns the most relevant answer.

🎯 Objectives

To build a beginner-friendly AI chatbot using Python

To understand basic NLP concepts like TF-IDF and cosine similarity

To provide instant responses to frequently asked questions

To create a simple web-based chatbot interface using Streamlit

🛠️ Technologies Used

Python

Streamlit (Web Interface)

Pandas (Data handling)

Scikit-learn

TF-IDF Vectorizer

Cosine Similarity

Natural Language Processing (NLP)

⚙️ How the Chatbot Works

The chatbot stores questions and answers in a CSV file

User inputs a question through the web interface

The input question is converted into numerical form using TF-IDF

Cosine similarity is used to find the closest matching question

The corresponding answer is displayed to the user

If no suitable match is found, the chatbot responds politely.

📂 Project Structure
Chatbot_AI/
│
├── app.py        # Main Streamlit application
├── data.csv      # FAQ dataset
└── README.md     # Project documentation

▶️ How to Run the Project

Install required libraries:

pip install streamlit pandas scikit-learn nltk numpy


Navigate to the project folder:

cd Chatbot_AI


Run the application:

streamlit run app.py


Open the browser and start chatting with the chatbot.

🚀 Future Enhancements

Add voice-based input

Connect chatbot to a database

Improve accuracy using deep learning models

Deploy the chatbot on cloud platforms

👩‍💻 Developed By

Preksha Jain
Krish
(B.Tech Student)

✅ HOW TO SAVE THIS

Open Notepad

Paste everything above

File → Save As

Name it:

README.md


Save inside your Chatbot_AI folder