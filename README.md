
# College FAQ Chatbot

## Project Description
The College FAQ Chatbot is a simple chatbot developed using Python and Streamlit. It helps users find answers to frequently asked college-related questions.

## Features
- Interactive chatbot interface
- Answers frequently asked questions
- Text preprocessing using NLTK
- Uses TF-IDF and cosine similarity to find matching questions
- Displays the most suitable answer

## Technologies Used
- Python
- Streamlit
- NLTK
- JSON

## Project Structure
Task2_FAQ_Chatbot/
|-- app.py
|-- faqs.json
|-- requirements.txt
|-- README.md

## Installation

1. Install Python.
2. Install the required libraries:

   pip install -r requirements.txt

3. Run the application:

   streamlit run app.py

## How It Works
1. The user enters a question.
2. The chatbot preprocesses the question.
3. It compares the question with stored FAQs using cosine similarity.
4. It displays the best matching answer.

## Developed For
CodeAlpha Artificial Intelligence Internship

## Author
Sri Vigna
