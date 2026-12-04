
import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another.")

languages = [
    "english",
    "telugu",
    "hindi",
    "french",
    "german",
    "spanish",
    "japanese",
    "chinese"
]

source_language = st.selectbox(
    "Select Source Language",
    languages,
    index=0
)

target_language = st.selectbox(
    "Select Target Language",
    languages,
    index=1
)

text = st.text_area(
    "Enter text to translate",
    placeholder="Type your text here..."
)

if st.button("Translate"):
    if text.strip():
        try:
            translator = MyMemoryTranslator(
                source=source_language,
                target=target_language
            )

            translated_text = translator.translate(text)

            st.subheader("Translated Text")
            st.success(translated_text)

            st.write("Copy your translation:")
            st.code(translated_text)

        except Exception as error:
            st.error(f"Translation failed: {error}")

    else:
        st.warning("Please enter some text first.")
