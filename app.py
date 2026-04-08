import streamlit as st

# import modules
from modules.regex_extractor import run_regex
from modules.document_analyzer import analyze_document
from modules.classifier import predict
from modules.similarity import compute_similarity
from modules.summarizer import summarize
from modules.sentiment import analyze_sentiment

st.set_page_config(
    page_title="NLP Toolkit",
    page_icon="🧠",
    layout="wide"
)

st.title("NLP Toolkit Web App")
st.markdown("A complete NLP suite: extraction, analysis, classification, similarity, summarization, and sentiment.")

menu = st.sidebar.radio("Select Feature", [
    "Regex Extractor",
    "Document Analyzer",
    "Text Classification",
    "Text Similarity",
    "Summarizer",
    "Sentiment Analysis"
])

if menu == "Regex Extractor":
    st.header("Regex Extractor")

    text = st.text_area("Enter text")

    if st.button("Extract"):
        result = run_regex(text)

        if result:
            st.success("Extraction Complete")
            st.json(result)
        else:
            st.warning("No patterns found")

elif menu == "Document Analyzer":
    st.header("Document Analyzer")

    text = st.text_area("Enter text")

    if st.button("Analyze"):
        result = analyze_document(text)

        st.subheader("Stats")
        st.write(f"Tokens: {result['num_tokens']}")
        st.write(f"Sentences: {result['num_sentences']}")

        st.subheader("Entities")
        st.json(result["entities"])

        st.subheader("Top Keywords")
        st.write(result["top_keywords"])

        st.subheader("Sentences")
        st.write(result["sentences"])

elif menu == "Text Classification":
    st.header("Text Classification")

    text = st.text_area("Enter text")

    if st.button("Predict"):
        try:
            label = predict(text)
            st.success(f"Predicted Class: {label}")
        except Exception as e:
            st.error(str(e))

elif menu == "Text Similarity":
    st.header("Text Similarity")

    col1, col2 = st.columns(2)

    with col1:
        text1 = st.text_area("Text 1")

    with col2:
        text2 = st.text_area("Text 2")

    if st.button("Compare"):
        result = compute_similarity(text1, text2)

        if "error" in result:
            st.error(result["error"])
        else:
            st.subheader("Similarity Scores")

            st.metric("Jaccard", result["Jaccard Similarity"])
            st.metric("Cosine", result["TF-IDF Cosine Similarity"])
            st.metric("Character", result["Character Similarity"])

elif menu == "Summarizer":
    st.header("Text Summarizer")

    text = st.text_area("Enter text")
    k = st.slider("Number of sentences", 1, 10, 3)

    if st.button("Summarize"):
        summary = summarize(text, k)

        st.subheader("✨ Summary")
        st.success(summary)

elif menu == "Sentiment Analysis":
    st.header("Sentiment Analysis")

    text = st.text_area("Enter text")

    if st.button("Analyze"):
        sentiment, score = analyze_sentiment(text)

        st.metric("Sentiment", sentiment)
        st.subheader("Scores")
        st.json(score)