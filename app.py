
import streamlit as st
import requests

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 Language Translation Tool")
st.write(
    "Translate text between multiple languages "
    "using an online translation API."
)

LANGUAGES = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Malayalam": "ml",
    "Kannada": "kn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru"
}

# Language selection
col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Source Language",
        list(LANGUAGES.keys()),
        index=0
    )

with col2:
    target_language = st.selectbox(
        "Target Language",
        list(LANGUAGES.keys()),
        index=1
    )

# Swap languages
if st.button("⇄ Swap Languages"):
    st.session_state.source = target_language
    st.session_state.target = source_language
    st.rerun()

# Input text
input_text = st.text_area(
    "Enter text to translate",
    height=150,
    placeholder="Type your text here..."
)

# Translation function
def translate_text(text, source, target):

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    data = response.json()

    if data.get("responseStatus") != 200:
        raise ValueError(
            data.get("responseDetails", "Translation failed")
        )

    translated = data.get("responseData", {}).get(
        "translatedText", ""
    )

    if not translated:
        raise ValueError("The API returned an empty translation.")

    return translated

# Translate button
if st.button("🌐 Translate", type="primary"):

    if not input_text.strip():
        st.warning("Please enter some text.")

    elif source_language == target_language:
        st.warning("Please select two different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):

                translated_text = translate_text(
                    input_text,
                    LANGUAGES[source_language],
                    LANGUAGES[target_language]
                )

            st.success("Translation completed!")

            st.subheader("Translated Text")

            st.text_area(
                "Result",
                value=translated_text,
                height=150
            )

            st.download_button(
                "Download Translation",
                data=translated_text,
                file_name="translated_text.txt",
                mime="text/plain"
            )

        except requests.exceptions.Timeout:
            st.error("Request timed out. Please try again.")

        except requests.exceptions.RequestException as error:
            st.error(f"Network/API connection error: {error}")

        except ValueError as error:
            st.error(f"Translation error: {error}")

        except Exception as error:
            st.error(f"Unexpected error: {error}")

st.divider()

st.caption(
    "Powered by MyMemory Translation API | "
    "CodeAlpha Artificial Intelligence Internship"
)
