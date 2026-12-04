
import streamlit as st
import json
import nltk
import math
from collections import Counter
from nltk.tokenize import RegexpTokenizer
from nltk.stem import PorterStemmer

# -------------------------------
# 1. Page Configuration
# -------------------------------

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 College FAQ Chatbot")
st.write("Ask me anything about college!")

# -------------------------------
# 2. Load FAQ Dataset
# -------------------------------

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

# -------------------------------
# 3. Text Preprocessing using NLTK
# -------------------------------

tokenizer = RegexpTokenizer(r"\w+")
stemmer = PorterStemmer()

stop_words = {
    "the", "is", "are", "a", "an", "to", "of",
    "for", "in", "on", "and", "how", "what",
    "can", "i", "do", "my", "me", "when"
}

def preprocess(text):
    words = tokenizer.tokenize(text.lower())

    words = [
        stemmer.stem(word)
        for word in words
        if word not in stop_words
    ]

    return words

# -------------------------------
# 4. Calculate TF-IDF and Cosine Similarity
# -------------------------------

def cosine_similarity(text1, text2, documents):
    words1 = preprocess(text1)
    words2 = preprocess(text2)

    if not words1 or not words2:
        return 0.0

    document_count = len(documents)

    document_frequency = {}

    for document in documents:
        for word in set(document):
            document_frequency[word] = (
                document_frequency.get(word, 0) + 1
            )

    def make_vector(words):
        counts = Counter(words)
        vector = {}

        for word, count in counts.items():
            tf = count / len(words)

            idf = math.log(
                (document_count + 1) /
                (document_frequency.get(word, 0) + 1)
            ) + 1

            vector[word] = tf * idf

        return vector

    vector1 = make_vector(words1)
    vector2 = make_vector(words2)

    common_words = set(vector1) & set(vector2)

    dot_product = sum(
        vector1[word] * vector2[word]
        for word in common_words
    )

    magnitude1 = math.sqrt(
        sum(value ** 2 for value in vector1.values())
    )

    magnitude2 = math.sqrt(
        sum(value ** 2 for value in vector2.values())
    )

    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0

    return dot_product / (magnitude1 * magnitude2)

# -------------------------------
# 5. Find the Best Matching FAQ
# -------------------------------

faq_questions = [faq["question"] for faq in faqs]

processed_documents = [
    preprocess(question)
    for question in faq_questions
]

def get_answer(user_question):

    best_score = 0
    best_answer = None

    for faq in faqs:

        score = cosine_similarity(
            user_question,
            faq["question"],
            processed_documents
        )

        if score > best_score:
            best_score = score
            best_answer = faq["answer"]

    if best_score >= 0.20:
        return best_answer

    return (
        "Sorry, I couldn't find a suitable answer. "
        "Please try asking another question."
    )

# -------------------------------
# 6. Chatbot Interface
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Welcome to the College FAQ Chatbot. How can I help you?"
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your question here...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    answer = get_answer(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    st.rerun()
