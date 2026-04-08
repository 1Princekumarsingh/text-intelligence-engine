import numpy as np
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from nltk.tokenize import sent_tokenize
from nltk.corpus import stopwords

nltk.download("punkt", quiet=True)
nltk.download("stopwords", quiet=True)

def summarize(text: str, n_sentences: int = 3) -> str:
    if not text.strip():
        return "Empty input!"

    sentences = sent_tokenize(text)

    if len(sentences) == 0:
        return "No valid sentences found."

    # adjust if user asks for too many sentences
    n_sentences = min(n_sentences, len(sentences))

    stop_words = stopwords.words("english")

    tfidf = TfidfVectorizer(stop_words=stop_words)
    tfidf_matrix = tfidf.fit_transform(sentences)

    # sentence scoring
    scores = np.sum(tfidf_matrix.toarray(), axis=1) / np.array(
        [len(s.split()) for s in sentences]
    )

    # get top sentences
    top_indices = list(np.argsort(scores)[-n_sentences:])
    top_indices.sort()  # preserve original order

    summary = " ".join([sentences[i] for i in top_indices])

    return summary