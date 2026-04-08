# 🧠 Text Intelligence Engine

A modular, end-to-end Natural Language Processing (NLP) toolkit built with **Python and Streamlit**, combining rule-based, linguistic, and machine learning techniques into a single interactive web application.

This project demonstrates how different NLP paradigms can work together in a unified system — from regex-based extraction to machine learning–driven classification.

---

## 🚀 Features

### 📌 Regex Extractor

Extract structured information from unstructured text using regular expressions:

* Emails
* URLs
* Phone numbers
* IP addresses
* Credit card numbers
* Dates, prices, hashtags, mentions

---

### 📊 Document Analyzer (spaCy-powered)

Perform advanced linguistic analysis:

* Tokenization (POS tags, lemmas, stopwords)
* Named Entity Recognition (NER)
* Noun phrase extraction
* Keyword extraction (frequency-based)
* Sentence segmentation

---

### 🤖 Text Classification (ML Pipeline)

A supervised machine learning pipeline built using:

* TF-IDF vectorization (n-grams: 1–3)
* Logistic Regression (class-balanced)

**Capabilities:**

* Multi-class classification (15 categories)
* Model persistence using `joblib`
* Real-time predictions within the app

---

### 🔍 Text Similarity Engine

Compare two texts using multiple techniques:

* **Jaccard Similarity** — word-level overlap
* **TF-IDF Cosine Similarity** — vector-based similarity
* **Character Similarity** — sequence matching

> Demonstrates how different similarity methods behave under varying conditions.

---

### ✂️ Text Summarizer

Extractive summarization using:

* TF-IDF–based sentence scoring
* Top-N sentence selection
* Order-preserving summaries

---

### 😊 Sentiment Analysis

Powered by VADER:

* Positive / Neutral / Negative classification
* Detailed polarity scores

---

## 🏗️ Project Structure

```
text-intelligence-engine/
│
├── app.py
├── modules/
│   ├── __init__.py
│   ├── regex_extractor.py
│   ├── document_analyzer.py
│   ├── classifier.py
│   ├── similarity.py
│   ├── summarizer.py
│   ├── sentiment.py
│
├── model/
│   └── model.pkl
│
├── data/
│   └── text_classification_dataset.csv
│
├── requirements.txt
├── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/text-intelligence-engine.git
cd text-intelligence-engine
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the spaCy model:

```bash
python -m spacy download en_core_web_sm
```

---

## ▶️ Running the App

```bash
streamlit run app.py
```

---

## 🧠 Design Philosophy

This project integrates multiple NLP paradigms:

* **Rule-based methods** → Regex extraction
* **Linguistic processing** → spaCy analysis
* **Statistical ML** → TF-IDF + Logistic Regression
* **Heuristic techniques** → Summarization & similarity

The focus is not just performance, but understanding how different approaches complement each other in real-world systems.

---

## 📉 Limitations

* TF-IDF similarity lacks semantic understanding
* Summarization is extractive (not abstractive)
* Model performance depends on dataset quality
* No deep learning models included (yet)

---

## 🔮 Future Improvements

* Integrate transformer-based models (BERT, SentenceTransformers)
* Add semantic similarity (context-aware embeddings)
* Implement explainability (SHAP, feature importance)
* Support file uploads (PDF, TXT)
* Enhance UI with visualizations and dashboards
* Deploy as a cloud-based application

---

## 🙌 Motivation

This project began as a collection of small NLP experiments and evolved into a unified system.

The objective was to move beyond isolated scripts and build a structured, real-world NLP application.

---

## 👨‍💻 Author

Developed with a focus on practical learning, system design, and applied NLP.

---

## ⭐ Support

If you found this project useful, consider giving it a star ⭐ and contributing to its improvement!
