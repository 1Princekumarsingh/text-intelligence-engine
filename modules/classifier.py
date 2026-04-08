import os
import joblib
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# train function
def train_and_save_model(model_path: str = "model/model.pkl"):
    df = pd.read_csv("text_classification_dataset.csv")
    df.columns = df.columns.str.strip()

    y = df["label"]
    X = df["text"].astype(str)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    pipe = Pipeline([
        ('tfidf', TfidfVectorizer(
            ngram_range=(1, 3),
            stop_words='english',
            max_features=5000,
            lowercase=True
        )),
        ('clf', LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )),
    ])

    pipe.fit(X_train, y_train)
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(pipe, model_path)
    print("Model trained and saved successfully!")
    return pipe
    
# load model
def load_model(model_path="model/model.pkl"):
    if not os.path.exists(model_path):
        return None
    return joblib.load(model_path)

# load model
model = load_model()

if __name__ == "__main__":
    train_and_save_model()
    model = load_model()

# predict function
def predict(text: str):
    if model is None:
        raise ValueError("Model not found. Train it first.")
    if not text.strip():
        return "Empty input!"
    return model.predict([text])[0]