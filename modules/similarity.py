from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from difflib import SequenceMatcher

# Jaccard Similarity
def jaccard_similarity(a: str, b: str) -> float:
    A, B = set(a.lower().split()), set(b.lower().split())
    
    if len(A | B) == 0:
        return 0.0  
      
    return len(A&B)/len(A|B) 

# tf-idf cosine similarity
def tfidf_cosine_similarity(text1: str, text2: str) -> float:
    tfidf = TfidfVectorizer()

    tfidf_matrix = tfidf.fit_transform([text1, text2])
    cos_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return float(cos_sim[0][0])

# character-level ratio
def char_similarity(text1: str, text2: str) -> float:
    return SequenceMatcher(None, text1, text2).ratio()

# main function
def compute_similarity(text1: str, text2: str) -> dict:
    if not text1.strip() or not text2.strip():
        return {"error": "Both inputs are required"}
   
    text1 = text1.lower()
    text2 = text2.lower()
    
    return {
        "Jaccard Similarity": round(jaccard_similarity(text1, text2), 4),
        "TF-IDF Cosine Similarity": round(tfidf_cosine_similarity(text1, text2), 4),
        "Character Similarity": round(char_similarity(text1, text2), 4),
    }