import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

nltk.download("vader_lexicon", quiet=True)

# load once 
sia = SentimentIntensityAnalyzer()

def analyze_sentiment(text: str):
    if not text.strip():
        return "⚠️ Empty input!", {}

    score = sia.polarity_scores(text)
    compound = score["compound"]

    if compound >= 0.05:
        sentiment = "Positive"
    elif compound <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, score